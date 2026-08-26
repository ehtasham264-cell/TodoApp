from django.contrib import admin
from .models import Task

# Register your models here.

@admin.register(Task)
class adminTask(admin.ModelAdmin):
    list_display=('title','completed','created_at')
    
   
