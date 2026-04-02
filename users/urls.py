from django.urls import path
from . import views
from .views import LoginView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
]
