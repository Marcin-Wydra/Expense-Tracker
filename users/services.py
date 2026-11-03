from django.contrib.auth.models import User
from django.core.mail import send_mail


def send_welcome_email(user_id: int) -> None:
    user = User.objects.filter(pk=user_id).first()
    if not user:
        return
    if not user.email:
        return
    message = f"Welcome {user.first_name} on Budget app"
    send_mail(
        subject="Welcome", message=message, recipient_list=[user.email], from_email=None
    )
