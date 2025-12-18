from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('mood/', views.mood_view, name='mood'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('todo/', views.todo_view, name='todo'),
    path('highlight/', views.highlight_view, name='highlight'),
    path('importantdates/', views.important_dates_view, name='important_dates'),
]