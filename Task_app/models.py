from django.db import models

# Create your models here.
class TaskModel(models.Model):
    taskTitle = models.CharField(max_length=25)
    taskDescription = models.TextField()
    is_completed = models.BooleanField(default=False)
    