from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from rest_framework.parsers import JSONParser
from planner.models import Course, Program
from planner.serializers import CourseSerializer, ProgramSerializer
import json

# Create your views here.
def index(request):
    return HttpResponse("Hello World!")

def course_list(request):
    """List all courses"""
    if request.method == "GET":
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return JsonResponse(serializer.data, safe=False)
    
def course_options_list(request):
    if request.method == "GET":
        courses = Course.objects.all()
        options = []
        for course in courses:
            options.append({"id": course.course_code, "name": course.course_code})
        
        return JsonResponse(options, safe=False)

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
    
def program_type_list(request, type):
    """List all programs"""
    if request.method == "GET":
        programs = Program.objects.filter(program_type=type)
        serializer = ProgramSerializer(programs, many=True)
        return JsonResponse(serializer.data, safe=False)
    
def program_options_list(request):
    if request.method == "GET":
        programs = Program.objects.all()
        options = []
        for program in programs:
            options.append({"id": program.pk, "name": program.name, "type": program.program_type})
        
        return JsonResponse(options, safe=False)

def program_detail(request, id):
    """Retrieve a program"""
    try:
        program = Program.objects.get(pk=id)
    except Program.DoesNotExist:
        return HttpResponse(status=404)
    if request.method == "GET":
        serializer = ProgramSerializer(program)
        return JsonResponse(serializer.data)