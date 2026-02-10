from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
  
def get_students(request):
    try:
        students = User.objects.filter(groups__name='student')
        return render(request,'students.html',{'students':students})
    
    except Exception as e:
        print(e)
        return HttpResponse(str(e))
