from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CustomUser
# Create your views here.

def register(request):
    if request.method == "POST":
        email = request.POST.get("email")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        password = request.POST.get("password")
        phone = request.POST.get("phone")
        photo = request.FILES.get("photo")  # Handle file upload

        # Check if user already exists
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        if not email or not password:
            messages.error(request, "Email and password are required.")
            return redirect("register")
        
        CustomUser.objects.create(
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password,
            phone=phone,
            photo=photo
        )
        messages.success(request, "Account created successfully! Please log in.")
        return redirect("login")

    return render(request, "Authentication/Register.html")
    
# make a function Login to log in user by email and password and save a session for him to use later
def Login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = CustomUser.objects.get(email=email)
            if user.password == password:  
                request.session['user_id'] = user.id  # Save user ID in session
                messages.success(request, "Logged in successfully!")

                if user.role == 'admin':
                    return redirect("AdminDashboard")
                else:
                    return redirect("CustomerDashboard")
            else:
                messages.error(request, "Invalid password.")
        except CustomUser.DoesNotExist:
            messages.error(request, "User does not exist.")

    return render(request, "Authentication/Login.html")




