from django.urls import path
from .views import (
    AccountListView,
    AccountCreateView,
    AccountUpdateView,
    AccountDeleteView,
)

urlpatterns = [
    path("", AccountListView.as_view(), name="account"),
    path("add/", AccountCreateView.as_view(), name="add_account"),
    path("edit/<int:pk>/", AccountUpdateView.as_view(), name="edit_account"),
    path("delete/<int:pk>/", AccountDeleteView.as_view(), name="delete_account"),
]
