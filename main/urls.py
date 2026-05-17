from django.urls import  path
from .views import all_courses,detail_course
urlpatterns = [
    path('',all_courses,name='all_courses'),
    path('course/<int:course_id>/',detail_course,name='detail')
]