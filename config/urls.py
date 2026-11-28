from django.contrib import admin
from django.urls import path
from gapk_frames import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.about, name='home'),
    path('about/', views.about, name='about'),
    path('story/', views.story, name='story'),
    path('vision/', views.vision, name='vision'),
    path('awards/', views.awards, name='awards'),
    path('film/', views.film, name='film'),
]