from celery import shared_task
from users.services import send_welcome_email


@shared_task
def send_welcome_email_task(user_id: int) -> None:
    send_welcome_email(user_id)
