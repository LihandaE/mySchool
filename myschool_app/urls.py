from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView, name='home'),
     path('school/', views.school_list, name='schoolList'),
    path('subcribe/', views.subscribe, name='subscribe'),
     path('add-school/', views.add_school, name='add_school'),
]