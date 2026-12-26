from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

from django.utils import timezone

class Client(models.Model):
    """Получатель рассылки."""
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150, verbose_name='ФИО')
    comments = models.TextField(blank=True, verbose_name='Комментарии')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='clients')

    def __str__(self):
        return self.email


class Massage(models.Model):
    """Шаблон сообщения."""
    subject = models.CharField(max_length=255, verbose_name='Тема')
    body = models.TextField(verbose_name='Текст сообщения')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='messages')

    def __str__(self):
        return self.subject


class Mailing(models.Model):
    """Рассылка."""
    PERIOD_CHOICES = [
        ("once", "Однократная рассылка"),
        ("daily", "Ежедневная рассылка"),
        ("weekly", "Еженедельная рассылка"),
        ("monthly", "Ежемесячная рассылка"),
        ]
    STATUS_CHOICES = [
        ("created", "Создана"),
        ("started", "Запущена"),
        ("completed", "Завершена"),
        ]

    start_at = models.DateTimeField(verbose_name='Дата и время начала')
    end_at = models.DateTimeField(verbose_name='Дата и время окончания')
    period = models.CharField(max_length=10, choices=PERIOD_CHOICES, default="once")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="created")
    massages = models.ForeignKey(Massage, on_delete=models.CASCADE, related_name='mailings')
    clients = models.ManyToManyField(Client, related_name='mailings')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='mailings')

    def __str__(self):
        return f"Рассылка {self.pk} ({self.get_status_display()})"


class MailingAttempt(models.Model):
    """Попытка отправки рассылки."""
    attempt_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=Mailing.STATUS_CHOICES)
    server_response = models.TextField(blank=True)
    malling = models.ForeignKey(Mailing, on_delete=models.CASCADE, related_name='attempts')
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='attempts')


