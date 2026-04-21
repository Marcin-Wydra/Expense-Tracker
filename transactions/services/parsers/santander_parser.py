import os
from datetime import datetime
from decimal import Decimal

from transactions.services.parsers.base_parser import BaseParser
from transactions.services.parsers.parsed_transaction import ParsedTransaction


class SantanderParser(BaseParser):
    def parse_file(self, file) -> list[ParsedTransaction]:
        results: list[ParsedTransaction] = []

        if isinstance(file, (str, bytes, os.PathLike)):
            f = open(file, encoding="utf-8-sig", newline="")
            content = f.read()
            f.close()
        else:
            raw = file.read()
            content = raw.decode("utf-8-sig")
        content = content.splitlines()[1:]
        for line in content:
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
