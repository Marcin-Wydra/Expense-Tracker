from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save
from categories.models import Category

categories = [
    ("Wynagrodzenie", "INCOME"),
    ("Samochód", "EXPENSE"),
    ("Jedzenie", "EXPENSE"),
    ("Subskrypcje", "EXPENSE"),
    ("Opłaty", "EXPENSE"),
    ("Inne", "EXPENSE"),
]


@receiver(post_save, sender=User)
def create_user_categories(sender, instance, created, **kwargs):
    if created:
        for category in categories:
            Category.objects.create(
                category=category[0], type=category[1], user=instance
            )
