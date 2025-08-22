from django.urls import path
from Task_app.views import Home, AddTask, TaskList, DeleteTask, EditTask, CompletedTaskList, CompleteTask
urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('add_tasks/', AddTask.as_view(), name='add tasks'),
    path('show_tasks/', TaskList.as_view(), name='show tasks'),
    path('delete/<int:pk>', DeleteTask.as_view(), name='delete'),
    path('edit/<int:pk>', EditTask.as_view(), name='edit'),
    path('completed_task/', CompletedTaskList.as_view(), name='completed tasks'),
    path('complete_task/<int:pk>', CompleteTask.as_view(), name='complete tasks'),
]
