from django.urls import path
from . import views
from .views import CreateTransaction

urlpatterns = [
    path("", CreateTransaction.as_view(), name="transactions"),
    path("add/", views.add_transaction, name="add_transaction"),
    path("import/", views.import_transactions, name="import_transactions"),
]
