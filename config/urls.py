from django.contrib import admin
from django.urls import path
from portfolio import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('projects/<slug:slug>/', views.detail, name='detail'),
    path('skills/', views.skills, name='skills'),
    path('resume/', views.resume, name='resume'),
    path('contact/', views.contact, name='contact'),
    path('health/', views.health, name='health'),
    path('admin/', admin.site.urls),
]
