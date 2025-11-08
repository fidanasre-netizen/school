from django.db import models

# Create your models here.

class EmployeeModel(models.Model):
    e_Name = models.CharField(max_length=100)
    e_Age = models.IntegerField()
    e_Email = models.EmailField()
    e_Phone = models.CharField()
    e_Qualification = models.CharField(max_length=150)  # ✅ fix typo

 # <- this field must exist

# class Tasks(models.Model):
#     title=models.CharField(max_length=100)
#     description=models.CharField(max_length=250)
#     date=models.DateField()



class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    batch = models.CharField(max_length=50)
    image = models.ImageField(upload_to='students/', null=True, blank=True)

    def __str__(self):
        return self.name





class Tasks(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=250)
    date=models.DateField()