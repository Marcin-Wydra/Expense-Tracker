from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save
from categories.models import DefaultCategory, Category


@receiver(post_save, sender=User)
def create_user_categories(sender, instance, created, **kwargs):
    if created:
        defaults = DefaultCategory.objects.all()

        for category in defaults:
            Category.objects.create(
                name=category.name, type=category.type, user=instance
            )
