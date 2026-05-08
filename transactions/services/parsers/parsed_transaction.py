from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal


@dataclass
class ParsedTransaction:
    date: date
    amount: Decimal
    description: str

    value_date: date
    balance: Decimal
    currency: str = "PLN"

    raw_data: dict = field(default_factory=dict)
    raw_fields: list = field(default_factory=list)
    hash_extra: str = ""

    # def __hash__(self):
    #     return hash((self.name, self.eid))
