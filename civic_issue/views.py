from django.shortcuts import render
from django.http import JsonResponse

def index(request):
    return render(request, "index.html")   # your given HTML


from django.shortcuts import render, redirect
from .models import Report

def report(request):
    if request.method == "POST":
        category = request.POST.get("category")
        title = request.POST.get("title")
        description = request.POST.get("description")
        location = request.POST.get("location")
        email = request.POST.get("email")
        photo = request.FILES.get("photo")  # file input

        # Save into DB
        Report.objects.create(
            category=category,
            title=title,
            description=description,
            location=location,
            email=email,
            photo=photo
        )

        return redirect("dashboard")

    return render(request, "report.html")



def dashboard(request):
    return render(request, "dashboard.html")

from django.shortcuts import render, redirect
from .models import User

# Sign Up / Register
def signin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
    
        
        # Check if user already exists
        if User.objects.filter(username=username).exists():
            return render(request, "signin.html", {"error": "Username already taken"})
        
        user = User(username=username, email=email, password=password)
        user.save()
        return redirect('login')  # redirect to login page after signup

    return render(request, "signin.html")

def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(username=username, password=password)
            # You can set session here: request.session['user'] = user.id
            return redirect('dashboard')  # login success
        except User.DoesNotExist:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "user_dashbord.html")

# def dashboard(request):
#     return render(request, "user_dashboard.html")
