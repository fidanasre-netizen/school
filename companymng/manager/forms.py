from django import forms
from .models import Students
# from .models import Tasks

class EmployeeForm(forms.Form):
    name=forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control","placeholder":"Enter Name"}))
    age=forms.IntegerField(widget=forms.NumberInput(attrs={"class":"form-control"}))
    email=forms.EmailField(widget=forms.EmailInput(attrs={"class":"form-control"}))
    phone=forms.CharField(widget=forms.NumberInput(attrs={"class":"form-control"}))
    qualification=forms.CharField(max_length=150,widget=forms.TextInput(attrs={"class":"form-control"}))


class StudentMForm(forms.ModelForm):
    class Meta:
        model=Students
        fields="__all__"
        widgets={
            "name":forms.TextInput(attrs={"class":"form-control"}),
            "age":forms.NumberInput(attrs={"class":"form-control"}),
            "batch":forms.TextInput(attrs={"class":"form-control"}),
            # "image":forms.FileInput(attrs={"class":"form-control"}),
        }  






class Taskform(forms.Form):
    Title=forms.CharField(max_length=100)
    Description=forms.CharField(max_length=250)
    Date=forms.CharField(max_length=100)