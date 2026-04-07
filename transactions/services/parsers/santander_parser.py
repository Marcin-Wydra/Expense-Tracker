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
        )

        df.columns = [
            "date",
            "value_date",
            "description",
            "col3",
            "col4",
            "amount",
            "balance",
            "index",
            "col8",
        ]

        results: list[ParsedTransaction] = []

        for _, row in df.iterrows():
            parsed = self._parse_row(row, path.name)
            if parsed is not None:
                results.append(parsed)
        return results
