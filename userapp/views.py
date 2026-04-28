from django.shortcuts import render, redirect
from .models import RegisterUser

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if RegisterUser.objects.filter(email=email).exists():
            return render(request, 'register.html', {'error': 'Email already exists'})

        RegisterUser.objects.create(name=name, email=email, password=password)
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = RegisterUser.objects.filter(email=email, password=password).first()

        if user:
            request.session['user_id'] = user.id
            request.session['user_name'] = user.name
            request.session['user_email'] = user.email
            return redirect('profile')
        else:
            return render(request, 'login.html', {'error': 'Invalid email or password'})

    return render(request, 'login.html')


def profile(request):
    if 'user_id' not in request.session:
        return redirect('login')

    user_data = {
        'name': request.session.get('user_name'),
        'email': request.session.get('user_email')
    }
    return render(request, 'profile.html', {'user': user_data})


def logout_view(request):
    request.session.flush()
    return redirect('login')