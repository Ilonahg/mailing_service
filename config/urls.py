from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.urls', namespace='users')),
    path('mailing/', include('mailing.urls', namespace='mailing')),

    # 👇 добавляем три простых редиректа:
    path('', lambda request: redirect('users:login')),          # при открытии сайта сразу на логин
    path('users/', lambda request: redirect('users:login')),    # при /users/ → логин
    path('mailing/', lambda request: redirect('mailing:mailing_list')),  # при /mailing/ → список рассылок
]
