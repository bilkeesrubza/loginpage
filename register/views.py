from django.shortcuts import render

from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login
from.forms import*

# Create your views here.
def loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user =authenticate(request,username =username,password=password)
        if user:
            login(request,user)
            return render(request,'success.html')
        else:
            print('invalid credential')

    return render(request,'login.html')

def Register(request):
    if request.method=="POST":
        form=RegForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(loginpage)
    else:
        form=RegForm()
    return render(request,'register.html',{'form':form})

def logout(request):
    return render(request,'login.html' )