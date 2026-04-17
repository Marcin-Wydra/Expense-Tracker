from django import forms

from accounts.models import Account
from transactions.models import Transaction


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["amount", "date", "description", "category", "account"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}


class CSVUploadForm(forms.Form):
    file = forms.FileField()
    account = forms.ModelChoiceField(queryset=Account.objects.none())
