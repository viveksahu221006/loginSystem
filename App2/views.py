from django.shortcuts import render,redirect

from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache

from django.contrib import messages 

# App2 ka  views
@never_cache
@login_required
def gotoEmpDashboard(request):
    return render(request,'empdashboard.html')


@login_required
def dispaly():
    pass

@login_required
def inserempdata():
    pass

@login_required
def updateemp():
    pass

@login_required
def deleteemp():
    pass


def signup(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        
        print(uname,email,password,confirm_password) 
        
        #check password
        if password != confirm_password:
            messages.error(request,"Plese enter similar password ")
            return redirect('signup') 
        
        
        #username --> already exists
        if User.objects.filter(username=uname).exists():
            messages.error(request,"Username already exists")
            return redirect('signup')
        #email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request,"Email already exists")
            return redirect('signup')
        
        x= User.objects.create_user(username=uname,email=email,password=password)
        print(x)
        login(request,x)
        
        
        messages.success(request,"Username register successfull")
        return redirect('index')              
        
    return render(request,'signupform.html')



def emplogin(request):
    if request.method=='POST':
        u=request.POST.get('uname')
        p=request.POST.get('pwd')
        
        #user password ko check karege ya authanticat
        x=authenticate(username=u,password=p)
        
        request.session['username']=u
        print('Session id--->',u)
        if x is not None:
            login(request,x)
            request.session['username']=u
            print('Session id--->',u)
            request.session.set_expiry(30)
            
            return redirect("empDashboard")
        messages.error(request,"plese Enter Correct Username or Password")
        return redirect('login')
        
        
    return render(request,"loginform.html")



def llogout(request):
    
    logout(request)  #yeh function built in hai uper import kiya h
    request.session.flush()
    return redirect('index')

        