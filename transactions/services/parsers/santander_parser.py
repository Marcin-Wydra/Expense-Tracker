from datetime import datetime
from decimal import Decimal
from pathlib import Path
import pandas as pd

from transactions.services.parsers.base_parser import BaseParser
from transactions.services.parsers.parsed_transaction import ParsedTransaction


class SantanderParser(BaseParser):
    def parse_file(self, path: Path) -> list[ParsedTransaction]:
        df = pd.read_csv(
            path,
            sep=",",
            encoding="utf-8",
            dtype=str,
            keep_default_na=False,
            header=None,
        )

        results: list[ParsedTransaction] = []

        for _, row in df.iterrows():
            parsed = self._parse_row(row)
            if parsed is not None:
                results.append(parsed)
        return results

    def _parse_row(self, row) -> ParsedTransaction | None:
        amount = Decimal(row[5].replace(",", "."))

        return ParsedTransaction(
            date=datetime.strptime(row[0], "%d/%m/%Y").date(),
            value_date=datetime.strptime(row[1], "%d/%m/%Y").date(),
            amount=amount,
            description=row[2],
        )
