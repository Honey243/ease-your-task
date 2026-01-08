from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_active=True  # ✅ DEV MODE
        )

        messages.success(request, 'Account created successfully. Please login.')
        return redirect('login')

    return render(request, 'accounts/register.html')


@login_required
def profile(request):
    return render(request, 'accounts/profile.html')

@login_required
def edit_profile(request):
    user = request.user

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')

        # Check username uniqueness
        if User.objects.exclude(id=user.id).filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('edit_profile')

        # Check email uniqueness
        if User.objects.exclude(id=user.id).filter(email=email).exists():
            messages.error(request, 'Email already in use')
            return redirect('edit_profile')

        user.username = username
        user.email = email
        user.save()

        messages.success(request, 'Profile updated successfully')
        return redirect('profile')

    return render(request, 'accounts/edit_profile.html')
