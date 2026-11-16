import os
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import BinaryIO

from transactions.services.parsers.base_parser import BaseParser
from transactions.services.parsers.parsed_transaction import ParsedTransaction


class SantanderParser(BaseParser):
    def parse_file(self, file: str | Path | BinaryIO) -> list[ParsedTransaction]:
        results: list[ParsedTransaction] = []

        if isinstance(file, (str, os.PathLike)):
            with open(file, encoding="utf-8-sig", newline="") as f:
                content = f.read()
        else:
            content = file.read().decode("utf-8-sig")

        lines = content.splitlines()[1:]
        for line in lines:
            line = line.strip()
            if not line:
                continue

            if line.startswith('"') and line.endswith('"'):
                line = line[1:-1]

            line = line.replace('""', "\x00")
            row = line.split(",")
            row = [field.replace("\x00", "") for field in row]

            if len(row) < 7:
                continue

            parsed = self._parse_row(row)
            if parsed is not None:
                results.append(parsed)

        return results

    def _parse_row(self, row: list[str]) -> ParsedTransaction | None:
        def clean_num(s: str) -> str:
            return (
                s.strip()
                .strip('"')
                .replace("\xa0", "")
                .replace(" ", "")
                .replace(",", ".")
            )

        return ParsedTransaction(
            date=datetime.strptime(row[0].strip(), "%d-%m-%Y").date(),
            value_date=datetime.strptime(row[1].strip(), "%d-%m-%Y").date(),
            description=row[2].strip(),
            amount=Decimal(clean_num(row[5])),
            balance=Decimal(clean_num(row[6])),
        )
