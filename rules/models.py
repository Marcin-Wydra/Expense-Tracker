from django.contrib.auth.models import User
from django.db import models
from categories.models import Category


class Rule(models.Model):
    keyword = models.JSONField(default=list)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
