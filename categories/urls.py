from django.urls import path
from . import views

urlpatterns = [
    path("", views.category, name="category"),
    path("<int:pk>/delete/", views.delete_category, name="delete_category"),
    path("<int:pk>/update/", views.update_category, name="update_category"),
]
