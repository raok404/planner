from django.test import TestCase
from planner.models import Course, Program
from backend.prereq_parser import Node
import csv

# Create your tests here.
# idea: make the course/program classes some functions to read in a line from csv, make object, and function to save to db
# could be useful to loop thru courses/stuff idk
#test all the models before committing...
class DBTestCase(TestCase):
    def setUp(self):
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
    
    def test_find(self):
        inputs = ["TPP3142", "ZOO4205C", "HFT4746"]
        outputs = ["Acting 3/2", "Invertebrate Biodiversity", "Smart Cities, Attractions, and Theme Parks"]
        for i in range(0, len(inputs)):
            with self.subTest(i = i):
                course = Course.objects.get(course_code=inputs[i])
                self.assertEqual(course.course_title, outputs[i], msg="Checking finding course title")
        
        course = Course.objects.get(course_code="PUR4203")
        course_tree = Node.get_root_from_json(course.prereqs_json)
        course_tree.print()
        self.assertEqual(course.prereqs_raw, "PUR 3000 with a minimum grade of C.", msg="Test getting raw prereqs")

        program = Program.objects.get(name="Computer Science (Herbert Wertheim College of Engineering)", program_type="major")
        print(program.recommended_courses.all())