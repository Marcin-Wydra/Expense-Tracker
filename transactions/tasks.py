from celery import shared_task
from django.contrib.auth import get_user_model

from accounts.models import Account
from rules.services.categorizer import categorize
from transactions.models import Transaction
from transactions.services.parsers import SantanderParser


@shared_task
def import_csv_task(file_path: str, account_id: int, user_id: int) -> None:
    User = get_user_model()

    user = User.objects.get(id=user_id)
    account = Account.objects.get(id=account_id)

    parser = SantanderParser()
    with open(file_path, "rb") as f:
        transactions = parser.parse_file(f)

    for t in transactions:
        import_hash = t.compute_hash(user_id=user_id, account_id=account_id)
        transaction, created = Transaction.objects.get_or_create(
            import_hash=import_hash,
            defaults={
                "date": t.date,
                "amount": t.amount,
                "description": t.description,
                "user": user,
                "account": account,
                "category": None,
            },
        )
        if created:
            categorize(transaction, user)
