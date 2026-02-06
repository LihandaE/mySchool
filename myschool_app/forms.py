from django import forms
from .models import *


class SchoolForm(forms.ModelForm):
    teachers= forms.ModelChoiceField(queryset=Teacher.objects.all(),
                                     empty_label='Select a Teacher')
    
    class Meta:
            model = School
            fields = ['school_name', 'address', 'location', 'teacher']

class TeacherForm(forms.ModelForm):

    class Meta:
        model =Teacher
        fields= ['first_name','last_name', 'email','image']
