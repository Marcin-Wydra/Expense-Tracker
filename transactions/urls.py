from django.urls import path
from . import views
from .views import CreateTransaction, TransactionList

urlpatterns = [
    path("", CreateTransaction.as_view(), name="transactions"),
    path("add/", TransactionList.as_view(), name="add_transaction"),
    path("import/", views.import_transactions, name="import_transactions"),
]
