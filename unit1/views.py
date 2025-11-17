import random
from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser
from django.contrib.auth.decorators import login_required

def home_view(request):
    return render(request, 'home.html')

@login_required
def teacher(request):
    stu = CustomUser.objects.filter(is_student=True)
    return render(request, 'teacher.html', {'stu': stu})


def base_view(request):
    return render(request, 'base.html')

def otp_view(request):
    """OTP verification view"""
    if request.method == 'POST':
        otp = request.POST.get('otp')
        try:
            user = CustomUser.objects.get(Otp=otp)
        except CustomUser.DoesNotExist:
            user = None

        if user:
            user.is_verified = True
            user.save()
            messages.success(request, 'Account verified — please login')
            return redirect('login')
        else:
            messages.error(request, 'Invalid OTP — please try again')
            return redirect('otp')

    return render(request, 'otp.html')


def register_view(request):
    """Register new user"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        image = request.FILES.get('image')

        if password1 != password2:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('register')

        otp = f"{random.randint(0, 9999):04d}"

        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1,
            image=image,
            Otp=otp,
        )

        # Send OTP
        send_otp_email(otp, email)
        messages.success(request, 'Account created — check your email for OTP')
        return redirect('otp')

    return render(request, 'reg.html')


def send_otp_email(otp, email):
    subject = 'Your One-Time Password (OTP)'
    message_body = f'Your OTP for account verification is: {otp}. It will expire in 5 minutes.'
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [email]
    send_mail(subject, message_body, from_email, recipient_list, fail_silently=False)


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Bypass verification for admin users
            if not user.is_superuser and not user.is_verified:
                messages.warning(request, 'Account not verified — please verify your email')
                return redirect('login')

            login(request, user)

            # Role-based redirects
            if user.is_superuser and user.is_staff:
                return redirect('admin:index')
            elif user.is_student:
                return redirect('home')
            elif user.is_teacher:
                return redirect('teacher')

            messages.warning(request, 'Unauthorized account type')
            logout(request)
            return redirect('login')

        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('login')


def forget_view(request):
    return render(request, 'forget.html')


