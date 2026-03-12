from django.contrib import admin
from .models import Category, DefaultCategory

# Register your models here.
admin.site.register(Category)
admin.site.register(DefaultCategory)
