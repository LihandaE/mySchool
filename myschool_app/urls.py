from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView, name='home'),
    path('school/', views.school_list, name='schoolList'),
    path('subcribe/', views.subscribe, name='subscribe'),
    path('add-school/', views.add_school, name='add_school'),
    path('add_teacher/', views.add_teacher, name='add_teacher'),
    path('teacher/', views.teacher_list, name='teacher'),


]