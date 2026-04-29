from rules.models import Rule


def categorize(transaction, user):
    rules = Rule.objects.filter(user=user)

    for rule in rules:
        for keyword in rule.keyword:
            if keyword.lower() in transaction.description.lower():
                transaction.category = rule.category
                transaction.save()
                return
