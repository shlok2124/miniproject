from django.urls import path
from . import views




urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_rumour, name='add_rumour'),
    path('view/', views.view_rumours, name='view_rumours'),
    path('check/', views.check_rumour, name='check_rumour'),
    path('latest/', views.latest_rumours, name='latest'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('update_status/<int:id>/', views.update_status, name='update_status'),

    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('team/', views.team, name='team'),
    path('hiw/', views.hiw, name='hiw'),
    path('wie/', views.wie, name='wie'),
    path('delete/<int:id>/', views.delete_rumour, name='delete_rumour'),
    path('statistics/', views.statistics, name='statistics'),
]