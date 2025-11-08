from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.views import View
from .forms import LoginForm
# Create your views here.
class HomeView(View):
    def get(self,request):
        return render(request,"index.html")


class LoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,"login.html",{"loginform":form})
    def post(self,request):
        form_data=LoginForm(data=request.POST)
        if form_data.is_valid():
            print(form_data.cleaned_data)
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            if uname=="manager" and pswd=="123":
                return redirect('mhome')
            else:
                return HttpResponse("invalid Username and Password")
            
        return HttpResponse("Login Failed")