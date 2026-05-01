from django.core.management.base import BaseCommand, CommandError
from planner.models import Course, Program


class Command(BaseCommand):
    help = "Wipe the Course and Program databases."

    def handle(self, *args, **options):
        try:
            Course.objects.all().delete()
            Program.objects.all().delete()
        except Exception as e:
            print(e)