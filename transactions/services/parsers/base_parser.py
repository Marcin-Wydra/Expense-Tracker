from abc import ABC, abstractmethod
from pathlib import Path

from transactions.services.parsers.parsed_transaction import ParsedTransaction


class BaseParser(ABC):
    @abstractmethod
    def parse_file(self, path: Path) -> list[ParsedTransaction]:
        pass

    @classmethod
    def detect(cls, path: Path) -> bool:
        return False
