from django.shortcuts import render
from .models import Course
# Create your views here.

def all_courses(request):
    courses = Course.objects.all()
    context = {
        'courses':courses
    }

    return render(request,'course/all_courses.html',context)


def detail_course(request,course_id):
    course = Course.objects.get(pk = course_id)
    return render(request,'course/detail.html',{'course':course})