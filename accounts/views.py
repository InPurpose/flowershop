# accounts/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # Default to customer
            customer_group = Group.objects.get(name='Customer')
            user.groups.add(customer_group)

            login(request,user)
            return redirect('accounts_home')
    
    else:
        form = UserCreationForm()
    
    return render(request,'accounts/register.html', {'form':form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('accounts_home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def index(request):
    return render(request,'accounts/index.html',{'user':request.user})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):
    if request.user.groups.filter(name='Employee').exists():
        user_type = '员工'
    elif request.user.groups.filter(name='Customer').exists():
        user_type = '客户'
    else:
        user_type = '未知'

    return render(request, 'accounts/dashboard.html', {'user_type': user_type})

