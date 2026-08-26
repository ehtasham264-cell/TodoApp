from django.urls import path
from . import views

app_name='todo'
urlpatterns=[
    path('',views.task_list,name="task_list"),
    path('add/',views.task_create,name="task_create"),
    path('update/<int:pk>/',views.update_task,name="update_task"),
    path('delete/<int:pk>/',views.delete_task,name="delete_task"),
    path('toggle/<int:pk>/',views.toggle_task,name="toggle_task"),
]