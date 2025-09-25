


from telegram import Bot
from bot.config import TELEGRAM_BOT_TOKEN

bot = Bot(token=TELEGRAM_BOT_TOKEN)

def send_telegram_notification(chat_id, message, username=None):
    try:
        bot.send_message(chat_id=chat_id, text=message)
        if username:
            print(f" + Уведомление отправлено пользователю {username}")
        else:
            print(" + Уведомление отправлено")
    except Exception as e:
        if username:
            print(f" ! Ошибка при отправке уведомления пользователю {username}: {e}")
        else:
            print(f" ! Ошибка при отправке уведомления: {e}")












  # def send_telegram_notification(user, event): 
    # if hasattr(user, 'profile') and user.profile.telegram_id:
    #     chat_id = user.profile.telegram_id
    #     message = f"Напоминание: завтра '{event.title}' в {event.location}. Не забудь!"
    #     try:
    #         bot.send_message(chat_id=chat_id, text=message)
    #         print(f" + Уведомление отправлено пользователю {user.username}")
    #     except Exception as e:
    #         print(f" ! Ошибка при отправке уведомления пользователю {user.username}: {e}")
    # else:
    #     print(f"[!] У пользователя {user.username} нет telegram_id")