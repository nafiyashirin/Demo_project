from django.urls import path
from . import views,user,course,student
urlpatterns = [
    path('',user.login_user,name='login-user'),
    path('register/',user.register_user,name='register-user'),
    path('create-course/',course.create_course,name='save-course'),
    path('courses/',course.view_courses,name='view-courses'),
    path('mentors/',user.get_mentors,name='mentors'),
    path('update-mentor-status',user.update_mentor,name='update-mentor-status'),
    path('get-students/',student.get_students,name='students'),
    path('get-course-data/',course.get_matching_course,name='course-data')
]
