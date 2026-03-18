from django.urls import path
from . import views

urlpatterns = [
    path("", views.account, name="account"),
    path("add/", views.add_account, name="add_account"),
]
