from django.shortcuts import render
from .models import Mailing, MailAttempt


def mailing_statistics(request):
    mailings = Mailing.objects.filter(owner=request.user)
    stats = []

    for mailing in mailings:
        total = MailAttempt.objects.filter(mailing=mailing).count()
        success = MailAttempt.objects.filter(mailing=mailing, status='success').count()
        failed = MailAttempt.objects.filter(mailing=mailing, status='failed').count()

        stats.append({
            'mailing': mailing,
            'total': total,
            'success': success,
            'failed': failed,
        })

    return render(request, 'mailing/statistics.html', {'stats': stats})
