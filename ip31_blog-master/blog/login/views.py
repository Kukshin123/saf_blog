from django.shortcuts import render, redirect
from .models import User
from .forms import UserForm
from .models import Role

def users(request):
    if request.session.get('user_id'):
        users = User.objects.all()
        l = request.session.get('login')
        return render(request, 'users.html', {'users': users})
    else:
        return render(request, 'login.html')

def add_user(request):
    if request.method == "POST":
        user = UserForm(request.POST)
        if user.is_valid():
            user.save()
        return redirect('/users/')
    else:
        form = UserForm()
        return render(request, "add_user.html", {'form': form})
    
def index(request):
    if request.session.get('user_id'):
        l = request.session.get('login')
        return render(request, 'index.html', {'login': l})
    else:
        return render(request, 'login.html')

def login(request):
    if request.method== "GET":
        return render(request, 'login.html')
    else:
        login = request.POST.get('login')
        password = request.POST.get('password')

        try:
            user = User.objects.get(login=login)
        except User.DoesNotExist:
            print("пользователь не найден")
            return redirect('/login')
        
        if password != user.password:
            print("пароль не верный")
            print(password)
            return redirect('/login')
        
            
        request.session['user_id'] = user.id
        request.session['login'] = user.login
        return redirect('/')
    
def logout_view(request):
    request.session.flush()
    return redirect('/login')

def for_authorized(request):
    return render(request, 'page_for_authorized.html')

# Create your views here.
from .decorators import login_required

@is_director
def for_director(request):
    return render(request, 'page_for_director.html')
