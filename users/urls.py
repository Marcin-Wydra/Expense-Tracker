from django.urls import path
from . import views
from .views import LoginView, RegisterView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("register/", RegisterView.as_view(), name="register"),
    path("logout/", views.logout_view, name="logout"),
]
