from django.urls import path
from . import views
from .views import CreateTransaction, TransactionList

urlpatterns = [
    path("", TransactionList.as_view(), name="transactions"),
    path("add/", CreateTransaction.as_view(), name="add_transaction"),
    path("import/", views.import_transactions, name="import_transactions"),
]
