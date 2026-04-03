from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal


@dataclass
class ParsedTransaction:
    date: date
    amount: Decimal
    description: str

    value_date: date
    value_amount: Decimal
    value_description: str
    currency = "PLN"
    balance: Decimal

    raw_data: dict = field(default_factory=dict)
    raw_fields: list = field(default_factory=list)
    hash_extra: str = ""
