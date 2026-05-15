from django.db import models
from backend.util_functions import get_prereq_tree_json
from backend.util_classes import CatalogWebsite
import json, uuid
# Create your models here.

class Course(models.Model):
    course_code = models.CharField(max_length=10, primary_key=True)
    course_title = models.CharField(max_length=150)
    credits_str = models.CharField(max_length=4)
    prereqs_raw = models.CharField(max_length=350)
    prereqs_json = models.JSONField(null=True, blank=True)
    coreqs_raw = models.CharField(max_length=250)
    coreqs_json = models.JSONField(null=True, blank=True)
    attributes = models.CharField(max_length=200)

    @classmethod
    def get_from_row(cls, row):
        """Create a Course object from a csv row iterable
        Row should be formatted course code, title, credits, prereqs, cleaned prereqs, coreqs, cleaned coreqs, attributes"""
        code = row[0]
        title = row[1]
        credits = row[2]
        prereq_str = row[3]
        if prereq_str:
            prereqs_json = json.loads(get_prereq_tree_json(prereq_str))
        coreq_str = row[5]
        if coreq_str:
            coreq_json = json.loads(get_prereq_tree_json(coreq_str))
        attrs = row[7]

        if not prereq_str and not coreq_str:
            book = cls(course_code=code, 
                    course_title=title,
                    credits_str=credits,
                    prereqs_raw=prereq_str,
                    coreqs_raw=coreq_str,
                    attributes=attrs)
        elif prereq_str:
            if coreq_str:
                book = cls(course_code=code, 
                    course_title=title,
                    credits_str=credits,
                    prereqs_raw=prereq_str,
                    prereqs_json=prereqs_json,
                    coreqs_raw=coreq_str,
                    coreqs_json=coreq_json,
                    attributes=attrs)
            else:
                book = cls(course_code=code, 
                    course_title=title,
                    credits_str=credits,
                    prereqs_raw=prereq_str,
                    prereqs_json=prereqs_json,
                    coreqs_raw=coreq_str,
                    attributes=attrs)
        else:
            book = cls(course_code=code, 
                    course_title=title,
                    credits_str=credits,
                    prereqs_raw=prereq_str,
                    coreqs_raw=coreq_str,
                    coreqs_json=coreq_json,
                    attributes=attrs)

        # apply the jsonify thing to the cleaned string...
        #check program too
        return book

class Program(models.Model):
    name = models.CharField(max_length=100)
    program_type = models.CharField(max_length=20)
    courses_text = models.CharField()
    recommended_courses = models.ManyToManyField(Course)

    @classmethod
    def get_from_row(cls, row):
        """Create a Program object from a csv row iterable
        CSV should be in format name, type, degree type, college, link, courses"""
        program = cls(name=row[0], program_type=row[1], courses_text=row[5])
        return program
    
    def add_courses(self, courses):
        for course in courses:
            try:
                match = Course.objects.filter(course_code=course)
                if not match:
                    row = CatalogWebsite.scrape_single_course(course)
                    new_course = Course.get_from_row(row)
                    new_course.save()
                    match = Course.objects.filter(course_code=course)
                if not match:
                    continue
                self.recommended_courses.add(match[0])
            except Exception as e:
                print(e)
                print(course)

class Plan(models.Model):
    plan = models.JSONField()
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)