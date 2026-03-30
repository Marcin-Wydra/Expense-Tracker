from django.urls import path
from . import views
from .views import AccountListView, AccountCreateView, AccountUpdateView

urlpatterns = [
    path("", AccountListView.as_view(), name="account"),
    path("add/", AccountCreateView.as_view(), name="add_account"),
    path("edit/<int:pk>/", AccountUpdateView.as_view(), name="edit_account"),
    path("delete/<int:pk>/", views.delete_account, name="delete_account"),
]
