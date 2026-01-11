from django.contrib import admin

# Register your models here.
from .models import course, student
admin.site.register(course)
admin.site.register(student)