from django.shortcuts import render
from django.core.cache import cache
from .models import Mailing, MailAttempt

def mailing_statistics(request):
    stats = cache.get('mailing_stats')

    if not stats:
        print("📦 Кеш не найден — создаём...")
        mailings = Mailing.objects.all()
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

        cache.set('mailing_stats', stats, 60 * 5)  # кэш на 5 минут

    return render(request, 'mailing/statistics.html', {'stats': stats})
