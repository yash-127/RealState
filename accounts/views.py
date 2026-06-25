from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.shortcuts import redirect, render
from .models import Profile

@csrf_exempt
def register(request):
    if request.method == "POST":

        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone = request.POST.get("phone")
        is_agent = request.POST.get("is_agent") == "True"

        if User.objects.filter(username=email).exists():
            return JsonResponse({"status": "error", "error": "Email already registered"})

        user = User.objects.create(
            username=email,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=make_password(password),
        )


        Profile.objects.create(
            user=user,
            phone=phone,
            is_agent=is_agent
        )

        response = redirect("home")
        response.set_cookie(
            "frontend_user",
            str(user.id),
            max_age=60*60*24,
            samesite="Lax"
        )

        return response

    return JsonResponse({"status": "error"})



@csrf_exempt

def custom_login(request):
    if request.method == "POST":

        email = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = User.objects.get(username=email)
        except User.DoesNotExist:
            return redirect("/?login_error=Email not found")

        if not user.check_password(password):
            return redirect("/?login_error=Wrong password")

  
        response = redirect("/?login_success=1")

        response.set_cookie(
            "frontend_user",
            str(user.id),
            max_age=60*60*24,
            samesite="Lax"
        )

        return response

    return redirect("/?login_error=Invalid request")



@csrf_exempt
def custom_logout(request):
    response = redirect("home")
    response.delete_cookie("frontend_user")
    return response





@csrf_exempt
def dashboard_login(request):

    if request.method != "POST":
        return redirect("/?login_error=Invalid request")

    email_or_username = request.POST.get("username")
    password = request.POST.get("password")

    if not email_or_username or not password:
        return redirect("/?login_error=Please enter login details")

    # Try login using email OR username
    try:
        user = User.objects.get(email=email_or_username)
    except User.DoesNotExist:
        try:
            user = User.objects.get(username=email_or_username)
        except User.DoesNotExist:
            return redirect("/?login_error=Account not found")

 
    if not user.check_password(password):
        return redirect("/?login_error=Wrong password")


    response = redirect("dashboard_home")

    response.set_cookie(
        "dashboard_user",
        str(user.id),
        max_age=60 * 60 * 24 * 7,     
        samesite="Lax",                
        secure=False,               
        httponly=True                 
    )

    return response

def dashboard_logout(request):
    response = redirect("dashboard_login_page")
    response.delete_cookie("dashboard_user")
    return response
