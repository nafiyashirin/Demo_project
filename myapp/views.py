
from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.

# def fn_index(request):
#     print(request)
#     print('fn_index called')
#     return HttpResponse("Hello, welcome to myapp index page!")

# def get_index_template(request):
#     return render(request, 'index.html')

# def post_user_data(request):
#     try:
#         print(request)
#         print(request.method)
        
#         if request.method == 'POST':
#             print(request.POST)
#             data = request.POST.get('mydata')
#             print(f"Received user data: {data}")
#             return HttpResponse("User data received via POST request.")
        
#         return render(request, 'index.html')
    
#     except Exception as e:
#         print(f"An error occurred: {e}")
#         return HttpResponse("An error occurred while processing your request.", status=500)


# def my_view(request):
#     print(request)
#     return render(request, 'index.html')  
# 
#   

def get_courses():
    course_list = [
        {
            'cid':'pyt1011',
            'cname':'Python Basics'
        },
        {
            'cid':'dj1011',
            'cname':'Django Basics'
        }  ,
        {
            'cid':'js1011',
            'cname':'JavaScript Basics'
        }

    ]
    return course_list




        