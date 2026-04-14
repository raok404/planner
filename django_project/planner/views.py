from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from rest_framework.parsers import JSONParser
from planner.models import Course, Program
from planner.serializers import CourseSerializer, ProgramSerializer

# Create your views here.
def index(request):
    return HttpResponse("Hello World!")

def course_list(request):
    """List all courses"""
    if request.method == "GET":
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return JsonResponse(serializer.data, safe=False)

def course_detail(request, code):
    """Retrieve a course"""
    try:
        course = Course.objects.get(course_code=code)
    except Course.DoesNotExist:
        return HttpResponse(status=404)
    if request.method == "GET":
        serializer = CourseSerializer(course)
        return JsonResponse(serializer.data)
    
def program_list(request):
    """List all programs"""
    if request.method == "GET":
        programs = Program.objects.all()
        serializer = ProgramSerializer(programs, many=True)
        return JsonResponse(serializer.data, safe=False)

def program_detail(request, id):
    """Retrieve a program"""
    try:
        program = Program.objects.get(pk=id)
    except Program.DoesNotExist:
        return HttpResponse(status=404)
    if request.method == "GET":
        serializer = ProgramSerializer(program)
        return JsonResponse(serializer.data)