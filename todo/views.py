from django.shortcuts import render,redirect

# Create your views here.
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,logout,login as auth_login
from todo import models
from todo.models import Todoo
from django.contrib.auth.decorators import login_required


def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        email = request.POST.get('email')
        pwd = request.POST.get('pwd')
        print(fnm,email,pwd)
        my_user = User.objects.create_user(fnm,email,pwd)
        my_user.save()
        return redirect('/loginn')
    return render(request,'signup.html')


def loginn(request):
    if request.method == "POST":
        fnm = request.POST.get('fnm')
        pwd = request.POST.get('pwd')
        print(fnm,pwd)
        userr = authenticate(request,username=fnm,password=pwd)
        if userr is not None:
            auth_login(request,userr)
            return redirect('/todos')
        else:
            return redirect('/loginn')
    return render(request,'login.html')


@login_required(login_url='/loginn')
def todos(request):
    if request.method == "POST":
        title = request.POST.get('title')
        print(title)
        TO = Todoo.objects.create(title = title,user= request.user)
        #TO = models.Todoo(title=title,user=request.user)
        TO.save()

        display = models.Todoo.objects.filter(user=request.user).order_by('-date')
        return redirect('/todos',{'display':display})
    display = models.Todoo.objects.filter(user=request.user).order_by('-date')
    return render(request,'todos.html',{'display':display})


@login_required(login_url='/loginn')
def edit_todo(request,si_no):
    if request.method == "POST":
        title = request.POST.get('title')
        print(title)
        TO = models.Todoo.objects.get(si_no=si_no)
        TO.title=title
        TO.save()
        user = request.user 
        return redirect('/todos')
    
    TO = models.Todoo.objects.get(si_no=si_no)
    return render(request,'edit_todo.html',{'TO':TO})


@login_required(login_url='/login')
def delete_todo(request,si_no):
    TO = models.Todoo.objects.get(si_no=si_no)
    TO.delete()
    return redirect('/todos')


def signout(request):
    logout(request)
    return redirect('/loginn')
