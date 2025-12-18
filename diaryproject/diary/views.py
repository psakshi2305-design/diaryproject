from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Mood, MonthlyHighlight, ImportantDate, Todo


# 🔐 LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'diary/login.html')


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return render(request, 'diary/logout.html')



# 🏠 DASHBOARD
@login_required
def dashboard(request):
    return render(request, 'diary/dashboard.html')


# 😊 MOOD VIEW
@login_required
def mood_view(request):
    if request.method == 'POST':
        mood = request.POST['mood']
        Mood.objects.create(user=request.user, mood=mood)

    moods = Mood.objects.filter(user=request.user)
    return render(request, 'diary/mood.html', {'moods': moods})


# ✨ MONTHLY HIGHLIGHTS
@login_required
def highlight_view(request):
    if request.method == 'POST':
        month = request.POST['month']
        highlight = request.POST['highlight']

        MonthlyHighlight.objects.create(
            user=request.user,
            month=month,
            highlight=highlight
        )

    highlights = MonthlyHighlight.objects.filter(user=request.user)
    return render(request, 'diary/highlight.html', {'highlights': highlights})


# 📌 IMPORTANT DATES
@login_required
def important_dates_view(request):
    if request.method == 'POST':
        title = request.POST['title']
        date = request.POST['date']

        ImportantDate.objects.create(
            user=request.user,
            title=title,
            date=date
        )

    dates = ImportantDate.objects.filter(user=request.user)
    return render(request, 'diary/important_dates.html', {'dates': dates})


# ✅ TODO LIST
@login_required
def todo_view(request):
    if request.method == 'POST':
        task = request.POST['task']
        Todo.objects.create(user=request.user, task=task)

    todos = Todo.objects.filter(user=request.user)
    return render(request, 'diary/todo.html', {'todos': todos})

# 📅 CALENDAR
def calendar_view(request):
    important_dates = ImportantDate.objects.all()
    highlights = MonthlyHighlight.objects.all()

    return render(request, 'diary/calendar.html', {
        'important_dates': important_dates,
        'highlights': highlights,
    })