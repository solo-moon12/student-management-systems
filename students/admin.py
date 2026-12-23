from django.contrib import admin
from .models import Student

# Register your models here
class Madmin (admin.ModelAdmin):
    list_display=('first_name','last_name','age','department','grade')

admin.site.register(Student,Madmin)