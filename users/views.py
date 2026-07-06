from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from .models import User
import bcrypt
# Create your views here.
def main_login(req):
    return render(req,'main.html')


def register(req):
    u=req.POST.get('username1')
    p=req.POST.get('password1')
    en_p=p.encode('utf-8')
    salt=bcrypt.gensalt(rounds=12)
    m=bcrypt.hashpw(en_p,salt).decode('utf-8')
    User.objects.create(username=u,password=m)
    return JsonResponse({'status':'ok'})
def login_status(req):
    u=req.POST.get('username')
    p=req.POST.get('password')
    s=User.objects.get(username=u)
    en_pass=p.encode('utf-8')
    h_pass=s.password.encode('utf-8')
    if bcrypt.checkpw(en_pass,h_pass):
        return JsonResponse({'status':'login success'})
    return JsonResponse({'status':'login failed please try again'})
    