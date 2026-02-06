from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display=('school_name', 'location','address','teacher',)

    list_filter=('location',)
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display=('first_name','last_name','email',)
   
admin.site.register(Subscriber)
    