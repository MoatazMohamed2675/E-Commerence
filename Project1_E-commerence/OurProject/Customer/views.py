from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from Authentication.models import CustomUser
# Create your views here.

def CustomerDashboard(request):
    user_id = request.session.get('user_id')
    user = CustomUser.objects.get(id=user_id)

    return render(request, 'Customer/Home.html' , {'user': user})


from Authentication.models import CustomUser


def update_profile(request):
    user_id = request.session.get('user_id')
    user = CustomUser.objects.get(id=user_id)

    if request.method == "POST":
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.userName = f"{user.first_name}{user.last_name}{user.id}"
        user.email = request.POST.get("email")
        user.phone = request.POST.get("phone")

        if "photo" in request.FILES:
            user.photo = request.FILES["photo"]

        user.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("CustomerDashboard")

    return render(request, "Customer/Home.html", {"user": user})




def change_password(request):
    user_id = request.session.get('user_id')
    user = CustomUser.objects.get(id=user_id)
    if request.method == "POST":
        old_password = request.POST.get("old_password")
        new_password1 = request.POST.get("new_password1")
        new_password2 = request.POST.get("new_password2")

        if not user.password == (old_password):
            messages.error(request, "Old password is incorrect.")
            return redirect("CustomerDashboard")

        if new_password1 != new_password2:
            messages.error(request, "New passwords do not match.")
            return redirect("CustomerDashboard")

        user.password=(new_password1)
        user.save()

        update_session_auth_hash(request, user)

        messages.success(request, "Password changed successfully!")
        return redirect("CustomerDashboard")

    return render(request, "Customer/Home.html", {"user": user})
    