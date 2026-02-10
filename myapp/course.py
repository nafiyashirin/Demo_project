
from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import Course
from datetime import datetime
import json




def create_course(request):
    # print(request)
    # print(request.method)
    if request.method == 'POST':
        print(request.POST)
        try:
            title       = request.POST.get('title')
            description = request.POST.get('description')
            
             # orm way to create a course
             # method 1
            created_at = datetime.now()
            course = Course(title=title, description=description, created_by=request.user, created_time=created_at)
            course.save()

            # method 2 
            # course = Course(course_name=course_name)
            # course.save()
            
            return render(request, 'index.html',{'message':'Course created successfully!'})
                # Here you would typically save the course to the database
        except Exception as e:
            print(f"Error creating course: {e}")    
            return HttpResponse(f"Error creating course: {e}", status=500)
    
    return render(request, 'index.html')

def view_courses(request):
    try:
        print(request.GET)

        courses = Course.objects.select_related('created_by').filter(created_by=request.user)
        for course in courses:
            print(course.created_by.first_name)
        # print(courses[0].created_by)
        return render(request, 'courses.html' ,{'course_list':courses})
         
    except Exception as e:
        print(f"Error retrieving courses: {e}")
        return HttpResponse(f"Error retrieving courses: {e}", status=500)


def get_matching_course(request):
    try:
        print(request.GET)
        query_str = request.GET.get('query')
        courses = Course.objects.filter(title__istartswith=query_str).values('id','title')
        print(courses)
        return JsonResponse({'course-data':list(courses)})
    except Exception as e:
        print(f"Error retrieving courses: {e}")
        return HttpResponse(f"Error retrieving courses: {e}", status=500)
