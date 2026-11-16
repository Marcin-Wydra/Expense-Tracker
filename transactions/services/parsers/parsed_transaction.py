import hashlib
from dataclasses import dataclass, field
import datetime
from decimal import Decimal


@dataclass
class ParsedTransaction:
    date: datetime.date
    amount: Decimal
    description: str

    value_date: datetime.date
    balance: Decimal
    currency: str = "PLN"

    raw_data: dict = field(default_factory=dict)
    raw_fields: list = field(default_factory=list)
    hash_extra: str = ""

    def compute_hash(self, user_id: int, account_id: int) -> str:
        raw = "|".join(
            [
                str(self.amount),
                str(self.date),
                str(user_id),
                str(account_id),
                self.description,
                str(self.balance),
            ]
        )
        return hashlib.sha256(raw.encode()).hexdigest()
