from django.shortcuts import render
from django.http import HttpResponse

from django.contrib.auth.models import User,Group
from django.contrib.auth import authenticate,login
from django.db.models import Q

def login_user(request):
    try:
        if request.method == 'POST':
            # print(request.POST)
            username = request.POST.get('username')
            password = request.POST.get('password')
            
            user = User.objects.get(username=username)
            
            if not user.is_active:
                return render(request,'login.html',{'message':"Your account is inactive. Please contact admin."})
            
            user = authenticate(request, username=username, password=password)
            
            if not user:
                return render(request,'login.html',{'message':"Invalid username or password."})
            
            login(request, user)
            return render(request, 'dashboard.html')
           

        return render(request, 'login.html')
    
    except User.DoesNotExist:
                return render(request,'login.html',{'message':"Invalid username or password."})
    
    except Exception as e:
        print(f"Error during login: {e}")
        return HttpResponse(f"Error during login: {e}", status=500)

def register_user(request):
    try:
        if request.method == 'POST':
            print(request.POST)

            firstName = request.POST.get('firstName')
            lastName  = request.POST.get('lastName')
            email     = request.POST.get('email')
            username  = request.POST.get('userName')  
            password  = request.POST.get('password')

            role_id  = request.POST.get('role')

            group = Group.objects.get(id=role_id)

            # Create new user

            user_exists = User.objects.filter(Q(username=username) | Q(email=email)).exists()

            if user_exists:
                return HttpResponse("User with this username or email already exists.", status=400)

            
            user = User.objects.create_user(
                    first_name=firstName,
                    last_name=lastName,
                    email=email,
                    username=username,
                    password=password,
                )
            
            if group.name  == 'mentor':
                user.is_active  = False
                user.save()
                

            user.groups.add(group)

            return render(request, 'login.html')
              
        # Fetch roles from the database... on GET request

        roles = Group.objects.filter(name__in=['mentor','student'])
        return render(request, 'user.html', {'roles': roles})
    
    except Exception as e:
        print(f"Error during registration: {e}")
        return HttpResponse(f"Error during registration: {e}", status=500)



def get_mentors(req):
    try:
        print()

        mentors = User.objects.filter(groups__name = 'mentor')
        return render(req,'mentors.html',{'mentors':mentors})
    
    except Exception as e:
         print(e)
         return HttpResponse(str(e))


def update_mentor(req):
    try:
        
        mentor_id = req.POST.get('mentor_id')
        print(mentor_id)
        mentor = User.objects.get(id=mentor_id)
        
        if mentor.is_active:
             mentor.is_active = False
        else:
             mentor.is_active = True
        
        mentor.save()

        return render(req,'mentors.html',{'mentors':[mentor]})
    
    except Exception as e:
         print(e)
         return HttpResponse(str(e))
     


          
     