from django.core.management.base import BaseCommand
from ...services.parsers import SantanderParser


class Command(BaseCommand):
    def handle(self, *args, **options):
        sp = SantanderParser()

        result = sp.parse_file("sample.csv")

        print(result)
        # with open('sample.csv', 'rb') as f:
        #     raw = f.read(200)
        # print(repr(raw))
