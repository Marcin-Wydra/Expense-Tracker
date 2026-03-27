from django.urls import path
from . import views

urlpatterns = [
    path("", views.view_transactions, name="transactions"),
    path("add/", views.add_transaction, name="add_transaction"),
    path("import/", views.import_transactions, name="import_transactions"),
]
