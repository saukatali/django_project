from django.db import models

# Create your models here.

class course(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class student(models.Model):
    full_name=models.CharField(max_length=100)
    age=models.IntegerField()
    course=models.ForeignKey(course,on_delete=models.CASCADE)
    def __str__(self):
        return self.full_name