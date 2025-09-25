
from django.utils import timezone
from datetime import timedelta
from main.models import Event, Registration
from bot.core import send_telegram_notification
from .models import Reminder
from django.utils import timezone

def send_reminders():
    tomorrow = timezone.now().date() + timedelta(days=1)
    events = Event.objects.filter(date__date=tomorrow) # Получаем события на завтра
    for fotosession in events:
        registrations = Registration.objects.filter(fotosession=fotosession)

        for reg in registrations:
            user = reg.user

            # Проверяим на наличие профиль и telegram
            if hasattr(user, 'profile') and user.profile.telegram_id:
                if reg.is_paid():
                    message = f" [+] Завтра '{fotosession.title}' в {fotosession.location}. Оплата получена. Приходи!)"
                else:
                    message = (
                        f" [-] Завтра '{fotosession.title}' в {fotosession.location}. "
                        f"Оплата не получена. Напоминаем, что вы можете оплатить участие в любое время!"
                    ) 
                send_telegram_notification(user.profile.telegram_id, message, username=user.username)
            else:
                print(f"[!] У пользователя {user.username} нет telegram_id")
            

            # Создаем напоминание
def send_reminder():
    reminders = Reminder.objects.filter(is_sent=False, is_active=True, remind_at__lte=timezone.now())

    for reminder in reminders:
        send_telegram_notification(reminder.message)
        reminder.is_sent = True
        reminder.save()
        