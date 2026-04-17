from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

from .models import Rumour
from .forms import RumourForm


# ✅ CHECK IF USER IS ADMIN
def is_admin(user):
    return user.is_superuser


# ✅ HOME PAGE
def home(request):
    latest_rumours = Rumour.objects.all().order_by('-created_at')[:5]
    return render(request, 'home.html', {'rumours': latest_rumours})


# ✅ ADD RUMOUR (ONLY ADMIN)
@login_required
@user_passes_test(is_admin)
def add_rumour(request):
    if request.method == 'POST':
        form = RumourForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "🎉 Your rumour was submitted successfully!")
            return redirect('dashboard')   # stay on same page
    else:
        form = RumourForm()

    return render(request, 'add_rumour.html', {'form': form})


# ✅ VIEW ALL RUMOURS
def view_rumours(request):
    filter_type = request.GET.get('filter', 'all')

    if filter_type == 'verified':
        rumours = Rumour.objects.filter(status__in=['true', 'false'])
    elif filter_type == 'unverified':
        rumours = Rumour.objects.filter(status='pending')
    else:
        rumours = Rumour.objects.all()

    rumours = rumours.order_by('-created_at')

    return render(request, 'view_rumours.html', {
        'rumours': rumours,
        'filter_type': filter_type
    })


# ✅ LATEST RUMOURS
def latest_rumours(request):
    rumours = Rumour.objects.all().order_by('-created_at')[:5]
    return render(request, 'latest_rumours.html', {'rumours': rumours})


# ✅ CHECK RUMOUR
def check_rumour(request):
    result = None

    if request.method == 'POST':
        text = request.POST.get('text')

        if text:
            if "fake" in text.lower():
                result = "❌ Likely Fake Rumour"
            else:
                result = "✅ May be True"

    return render(request, 'check_rumours.html', {'result': result})


# ✅ LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # redirect based on role
            if user.is_superuser:
                return redirect('/dashboard/')
            else:
                return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


# ✅ REGISTER
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'register.html')


# ✅ LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect('home')



from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

@login_required
def update_status(request, id):
    if not request.user.is_superuser:
        return redirect('/dashboard/')

    rumour = get_object_or_404(Rumour, id=id)

    if request.method == "POST":
        status = request.POST.get('status')

        if status == "true":
            rumour.status = "true"
            rumour.is_verified = True

        elif status == "false":
            rumour.status = "false"
            rumour.is_verified = True

        rumour.save()

    return redirect('/view/')




from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def team(request):
    return render(request, 'team.html')

def hiw(request):
    return render(request, 'hiw.html')

def wie(request):
    return render(request, 'wie.html')




# remove card function
from django.contrib import messages

@login_required
def delete_rumour(request, id):
    if not request.user.is_superuser:
        return redirect('/dashboard/')

    rumour = get_object_or_404(Rumour, id=id)
    rumour.delete()

    messages.success(request, "Rumour deleted successfully!")
    return redirect('/view/')


def statistics(request):
    # Dummy data (replace with database later)
    total_rumours = 120
    verified_true = 70
    verified_false = 50

    return render(request, 'statistics.html', {
        'total_rumours': total_rumours,
        'verified_true': verified_true,
        'verified_false': verified_false,
    })