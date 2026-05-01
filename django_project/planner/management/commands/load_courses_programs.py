from django.core.management.base import BaseCommand, CommandError
from planner.models import Course, Program
import csv

class Command(BaseCommand):
    help = "Load the programs.csv and courses.csv into the database."

    def handle(self, *args, **options):
        try:
            current = []
            with open("courses.csv", encoding="utf-8", newline="") as file:
                csvreader = csv.reader(file, delimiter=",", quotechar='"')
                for row in csvreader:
                    current = row
                    course = Course.get_from_row(row)
                    course.save()
            
            current = []
            with open("programs.csv", encoding="utf-8", newline="") as file:
                csvreader = csv.reader(file, delimiter=",", quotechar='"')
                for row in csvreader:
                    current = row
                    program:Program = Program.get_from_row(row)
                    program.save()
                    course_list = row[5].strip(";").split(";")
                    program.add_courses(course_list)
                    program.save()

        except Exception as e:
            print(current)
            print(e)