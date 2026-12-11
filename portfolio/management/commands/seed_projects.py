import json
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from portfolio.models import Project

class Command(BaseCommand):
    help = 'Add portfolio content without overwriting administrator edits.'

    @transaction.atomic
    def handle(self, *args, **options):
        records = json.loads((settings.BASE_DIR/'content/projects.json').read_text(encoding='utf-8'))
        created = 0
        for record in records:
            slug = record['slug']
            defaults = {key: value for key, value in record.items() if key != 'slug'}
            _, added = Project.objects.get_or_create(slug=slug, defaults=defaults)
            created += added
        self.stdout.write(self.style.SUCCESS(f'{created} projects added; existing entries preserved.'))
