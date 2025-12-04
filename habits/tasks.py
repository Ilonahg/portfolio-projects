import requests
from django.conf import settings
from celery import shared_task
from .models import Habit


@shared_task
def send_habit_reminder(habit_id):
    """
Sends a reminder in Telegram to perform the habit.

Args:
    habit_id (int): Identifier of the habit for which the notification should be sent.

The function retrieves the habit object from the database, composes the reminder text
and sends it to the user via the Telegram Bot API.
    """
    print(f"📬 Celery task started for habit_id={habit_id}")

    try:
        # Retrieve habit by ID
        habit = Habit.objects.get(id=habit_id)

        # Compose the message
        message = (
            f"🔔 Reminder! It's time to perform the habit: "
            f"{habit.action} в {habit.time.strftime('%H:%M')}."
        )
        print("📨 Message for Telegram:", message)

        # Retrieve the token and chat_id from environment variables
        bot_token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.TELEGRAM_CHAT_ID
        print(f"Use the token: {bot_token[:10]}... и chat_id: {chat_id}")

        # Send the message to the user
        if bot_token and chat_id:
            response = requests.post(
                f"https://api.telegram.org/bot{bot_token}/sendMessage",
                data={"chat_id": chat_id, "text": message},
                timeout=10
            )
            print("📤 Answer Telegram:", response.status_code, response.text)
        else:
            print("⚠️ Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID in settings.")

    except Habit.DoesNotExist:
        print(f"⚠️ Habit с id={habit_id} is not found. Reminder not sent.")
    except Exception as e:
        print(f"❌ Error while sending the notification: {e}")
