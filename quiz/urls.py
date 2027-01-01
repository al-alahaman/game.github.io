from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('play/<int:game_id>/', views.play, name='play'),
    path('result/<int:game_id>/', views.result, name='result'),
    path('rules/', views.rules, name='rules'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]
