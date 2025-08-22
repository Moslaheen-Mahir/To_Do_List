from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView
from Task_app.models import TaskModel
from Task_app.forms import TaskForm
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.views import View
# Create your views here.

class Home(TemplateView):
    template_name = 'home.html'
    
class AddTask(CreateView):
    model = TaskModel
    template_name = 'add_task.html'
    form_class = TaskForm
    success_url = reverse_lazy('show tasks')
    
class TaskList(ListView):
    model = TaskModel
    template_name = 'show_tasks.html'
    context_object_name = 'task_list'
    
    def get_queryset(self):
        return TaskModel.objects.filter(is_completed=False).order_by('taskTitle')

class CompleteTask(View):
    def get(self, request, pk):
        task = get_object_or_404(TaskModel, pk=pk)
        task.is_completed = True
        task.save()
        return redirect('completed tasks')
    
class CompletedTaskList(ListView):
    model = TaskModel
    template_name= 'completed_task.html'
    context_object_name = 'completed_list'
    
    def get_queryset(self):
        return TaskModel.objects.filter(is_completed=True).order_by('taskTitle')
    
class DeleteTask(DeleteView):
    model = TaskModel
    template_name = 'delete.html'
    success_url = reverse_lazy('show tasks')
    
class EditTask(UpdateView):
    model = TaskModel
    form_class = TaskForm
    template_name = 'add_task.html'
    success_url = reverse_lazy('show tasks')