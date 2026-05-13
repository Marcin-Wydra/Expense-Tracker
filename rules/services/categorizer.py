from django.contrib.auth.models import User

from rules.models import Rule
from transactions.models import Transaction


def categorize(transaction: Transaction, user: User) -> None:
    rules = Rule.objects.filter(user=user)

    for rule in rules:
        for keyword in rule.keyword:
            if keyword.lower() in transaction.description.lower():
                transaction.category = rule.category
                transaction.save()
                return
