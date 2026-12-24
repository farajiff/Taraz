from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import UserRegisterForm, UserProfileForm, LoginForm
from django.contrib.auth import login, authenticate, logout
from .models import UserProfile
from django.contrib import messages

# Create your views here.
def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data
            username = cd["username"]
            password = cd["password"]

            if '@' in username:
                user = User.objects.filter(email=username).first()
                if user:
                    username = user.username
            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user:
                login(request, user)
                profile = UserProfile.objects.filter(user=user).first()
                if profile:
                    return redirect('home')
                else:
                    return redirect('profile')
            else:
                messages.error(request, 'نام کاربری یا رمز عبور نادرست است.')
    else:
        form = LoginForm()

    return render(request, "login.html", {'form': form})


def register_view(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            cd= form.cleaned_data
            user=User.objects.create_user(
                username=cd["username"],
                email=cd["email"],
                password=cd["password"]
            )
            login(request, user)
            return redirect('profile')
    else:
        form = UserRegisterForm()
    return render(request, "register.html", {'form': form})

def profile_view(request):

    profile = UserProfile.objects.filter(user=request.user).first()

    if request.method == "POST":
        form = UserProfileForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data

            request.user.first_name = cd["first_name"]
            request.user.last_name = cd["last_name"]
            request.user.save()

            if profile:
                profile.age = cd["age"]
                profile.gender = cd["gender"]
                profile.height = cd["height"]
                profile.weight = cd["weight"]
                profile.target_weight = cd["target_weight"]
                profile.goal = cd["goal"]
                profile.activity = cd["activity"]
                profile.save()

            else:
                UserProfile.objects.create(
                    user=request.user,
                    age=cd["age"],
                    gender=cd["gender"],
                    height=cd["height"],
                    weight=cd["weight"],
                    target_weight=cd["target_weight"],
                    goal=cd["goal"],
                    activity = cd["activity"]
                )

            return redirect('home')

    else:
        if profile:
            form = UserProfileForm(initial={
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'age': profile.age,
                'gender': profile.gender,
                'height': profile.height,
                'weight': profile.weight,
                'target_weight': profile.target_weight,
                'goal': profile.goal,
                'activity': profile.activity
            })
        else:
            form = UserProfileForm()

    return render(request, 'profile.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('welcome')