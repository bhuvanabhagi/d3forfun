from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.conf import settings
from django.views import View
from django.contrib.auth import get_user_model
from social_django.utils import social_user

User = get_user_model()

class GoogleLogin(View):
    def get(self, request):
        return render(request, 'accounts/login.html')

    def post(self, request):
        email = request.POST.get('email')
        if email and email.endswith('@klh.edu.in'):
            user = authenticate(request, email=email)
            if user:
                login(request, user)
                return redirect('profile')
        return render(request, 'accounts/login.html', {'error': 'Invalid email or password'})

@login_required
def profile(request):
    return render(request, 'accounts/profile.html', {'user': request.user})