from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/courses/", views.course_list),
    path("api/courses/options/", views.course_options_list),
    path("api/courses/<str:code>/", views.course_detail),
    path("api/programs/", views.program_list),
    path("api/programs/options/", views.program_options_list),
    path("api/programs/<str:type>", views.program_type_list),
    path("api/programs/<int:id>/", views.program_detail),
    path("api/plans/<str:id>/", views.plan_detail),
    path("api/plans/", views.plan_list),
]