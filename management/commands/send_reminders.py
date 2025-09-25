from django.core.management.base import BaseCommand
from main.notifications import send_reminders

class Command(BaseCommand):
    help = "Send all due reminders via Telegram"

    def handle(self, *args, **kwargs):
        send_reminders()
        self.stdout.write(self.style.SUCCESS("Напоминания успешно отправлены!"))