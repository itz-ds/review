from reviews.models import Category
from django.core.management.base import BaseCommand
from typing import Any

class Command(BaseCommand):

    def handle(self, *args:Any, **option:Any):
        names = [
            'Book',
            'Movie',
            'Game'
        ]

        for name in names:
            Category.objects.create(
                name=name
            )
        self.stdout.write(self.style.SUCCESS('Complete!'))