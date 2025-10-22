from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
# from django.contrib.auth.decorators import login_required
from .forms import SignupForm

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignupForm()
    return render(request, 'account/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get("username")
        password = request.POST.get("password")
        # print("before auth", email, password)
        user = authenticate(request, username=email, password=password)
        # print("before auth", user)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'account/login.html', {'error': 'Invalid credentials '})
    return render(request, 'account/login.html')

def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.user_type == 'patient':
        return render(request, 'account/patient_dashboard.html')
    if request.user.user_type == 'doctor':
        return render(request, 'account/doctor_dashboard.html')
    return redirect('login') 