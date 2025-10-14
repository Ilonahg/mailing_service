from django.db import models
from django.conf import settings


class Client(models.Model):
    """Получатель рассылки"""
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150)
    comment = models.TextField(blank=True, null=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='clients'
    )

    def __str__(self):
        return self.full_name

    class Meta:
        permissions = [
            ("view_all_clients", "Может просматривать всех клиентов"),
        ]
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"


class Message(models.Model):
    """Сообщение для рассылки"""
    subject = models.CharField(max_length=255)
    body = models.TextField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    def __str__(self):
        return self.subject

    class Meta:
        permissions = [
            ("view_all_messages", "Может просматривать все сообщения"),
        ]
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"


class Mailing(models.Model):
    """Рассылка"""
    STATUS_CHOICES = [
        ('created', 'Создана'),
        ('started', 'Запущена'),
        ('finished', 'Завершена'),
    ]

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='created')
    message = models.ForeignKey(Message, on_delete=models.CASCADE)
    clients = models.ManyToManyField(Client)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='mailings'
    )

    def __str__(self):
        return f"Рассылка №{self.id} ({self.status})"

    class Meta:
        permissions = [
            ("view_all_mailings", "Может просматривать все рассылки"),
            ("disable_mailings", "Может отключать рассылки пользователей"),
        ]
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"


class MailAttempt(models.Model):
    """Попытка отправки письма"""
    STATUS_CHOICES = [
        ('success', 'Успешно'),
        ('failed', 'Неуспешно'),
    ]

    attempt_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    server_response = models.TextField(blank=True, null=True)
    mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.mailing} — {self.status} ({self.attempt_time})"

    class Meta:
        verbose_name = "Попытка отправки"
        verbose_name_plural = "Попытки отправок"
