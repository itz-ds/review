from reviews.models import Author
from django.core.management.base import BaseCommand
from typing import Any

class Command(BaseCommand):

    def handle(self, *args:Any, **option:Any):
        
        names = [
            'Dinesh',
            'Vasanth',
            'Ragavan',
            'Venkatraj',
            'Prasath'
        ]

        profile_pic_urls = [
            'https://picsum.photos/id/35/200',
            'https://picsum.photos/id/55/200',
            'https://picsum.photos/id/65/200',
            'https://picsum.photos/id/55/200',
            'https://picsum.photos/id/85/200',
        ]

        joined_on = [
            '2022-08-23',
            '2023-03-18',
            '2024-05-28',
            '2023-02-08',
            '2024-03-29',
        ]

        for name, profile_pic_url, date in zip(
            names,
            profile_pic_urls,
            joined_on
        ):
            Author.objects.create(
                name = name,
                profile_pic_url = profile_pic_url,
                joined_on = date
            )
        
        self.stdout.write(self.style.SUCCESS("Games populated successfully"))