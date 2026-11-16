from django.core.management.base import BaseCommand
from ...services.parsers import SantanderParser
from typing import Any


class Command(BaseCommand):
    def handle(self, *args: Any, **options: Any) -> None:
        sp = SantanderParser()

        result = sp.parse_file("sample.csv")

        print(result)
        # with open('sample.csv', 'rb') as f:
        #     raw = f.read(200)
        # print(repr(raw))
