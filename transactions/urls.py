from django.urls import path
from .views import CreateTransaction, TransactionList, ImportTransactions

urlpatterns = [
    path("", TransactionList.as_view(), name="transactions"),
    path("add/", CreateTransaction.as_view(), name="add_transaction"),
    path("import/", ImportTransactions.as_view(), name="import_transactions"),
]
