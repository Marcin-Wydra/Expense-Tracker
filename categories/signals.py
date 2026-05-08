from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save
from categories.models import Category
from typing import Any

categories = [
    ("Wynagrodzenie", "INCOME"),
    ("Samochód", "EXPENSE"),
    ("Jedzenie", "EXPENSE"),
    ("Subskrypcje", "EXPENSE"),
    ("Opłaty", "EXPENSE"),
    ("Inne", "EXPENSE"),
]


@receiver(post_save, sender=User)
def create_user_categories(
    sender: type[User], instance: User, created: bool, **kwargs: Any
) -> None:
    if created:
        for category in categories:
            Category.objects.create(name=category[0], type=category[1], user=instance)
