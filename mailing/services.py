from django.core.mail import send_mail
from .models import Mailing, MailAttempt


def send_mailing(mailing: Mailing):
    """Отправка рассылки всем клиентам и запись результата"""
    for client in mailing.clients.all():
        try:
            send_mail(
                subject=mailing.message.subject,
                message=mailing.message.body,
                from_email=mailing.owner.email,
                recipient_list=[client.email],
                fail_silently=False,
            )
            MailAttempt.objects.create(
                mailing=mailing,
                status='success',
                server_response='OK'
            )
        except Exception as e:
            MailAttempt.objects.create(
                mailing=mailing,
                status='failed',
                server_response=str(e)
            )
    mailing.status = 'finished'
    mailing.save()
