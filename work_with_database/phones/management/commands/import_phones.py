import csv

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        # Чтение данных из файла
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))
        # Создание записей в базе данных
        for phone in phones:
            try:
                Phone.objects.create(
                    id=phone['id'],
                    name=phone['name'],
                    price=phone['price'],
                    image=phone['image'],
                    release_date=phone['release_date'],
                    lte_exists=phone['lte_exists'],
                )
                print(f'Телефон {phone["name"]} добавлен')
            except Exception as e:
                print(f'Телефон {phone["name"]} не добавлен. Ошибка: {e}')
