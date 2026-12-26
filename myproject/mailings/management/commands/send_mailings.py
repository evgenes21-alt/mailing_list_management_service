from django.core.mail import send_mail
from django.core.management.base import BaseCommand
from django.utils import timezone
from myproject.mailings.models import Mailing, MailingAttempt


class Command(BaseCommand):
    help = "Отправка активных рассылок"

    def handle(self, *args, **options):
        now = timezone.now()
        mailings = Mailing.objects.filter(
            start_at__lte=now,
            end_at__gte=now,
            status="started",
        )
        for mailing in mailings:
            for client in mailing.clients.all():
                try:
                    send_mail(
                        subject=mailing.message.subject,
                        message=mailing.message.body,
                        from_email="твой_адрес@yandex.ru",
                        recipient_list=[client.email],
                        fail_silently=False,
                    )
                    MailingAttempt.objects.create(
                        mailing=mailing,
                        client=client,
                        status="success",
                        server_response="OK",
                    )
                except Exception as e:
                    MailingAttempt.objects.create(
                        mailing=mailing,
                        client=client,
                        status="failed",
                        server_response=str(e),
                    )
