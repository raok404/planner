from rest_framework import serializers
from planner.models import Course, Program, Plan

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["course_code", "course_title", "credits_str", "prereqs_raw", "prereqs_json", "coreqs_raw", "coreqs_json", "attributes"]

class ProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = ["id", "name", "program_type", "courses_text", "recommended_courses"]

class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = ["id", "plan"]