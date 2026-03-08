from django.shortcuts import render

# Create your views here.

from django.views.generic import CreateView
from django.views import View
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect
from .forms import RegisterForm

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'register.html'
    success_url = '/account/login'
    http_method_names = ['get', 'post']

class CustomLiginView(LoginView):
    template_name = 'login.html'

class CustomLogoutView(View):
    def get(self, request, *args, **kwargs):
        logout(request)
        return redirect('/table-booking/home/')
    
    def post(self,request, *args, **kwargs):
        logout(request)
        return redirect('/table-booking/home/')