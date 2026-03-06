from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render
from django.shortcuts import render

# Login page
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'login.html')

# Dashboard page (requires login)
def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'dashboard.html')

# Logout
def logout_view(request):
    logout(request)
    return redirect('login')



from django.shortcuts import render

def analytics_view(request):
    return render(request, 'analytics.html')

def dashboard_view(request):
    return render(request, 'dashboard.html')


def users_view(request):
    return render(request, 'users.html')

def settings_view(request):
    return render(request, 'settings.html')

def logout_view(request):
    return redirect('login')



from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        # Here you’d normally check username/password
        return redirect('dashboard')  # after login
    return render(request, 'login.html')