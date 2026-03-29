from django.urls import path
from . import views
from .views import AccountListView

urlpatterns = [
    path("", AccountListView.as_view(), name="account"),
    path("add/", views.add_account, name="add_account"),
    path("edit/<int:pk>/", views.edit_account, name="edit_account"),
    path("delete/<int:pk>/", views.delete_account, name="delete_account"),
]
