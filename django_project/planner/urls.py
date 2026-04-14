from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/courses/", views.course_list),
    path("api/courses/<str:code>/", views.course_detail),
    path("api/programs/", views.program_list),
    path("api/programs/<int:id>/", views.program_detail),
]