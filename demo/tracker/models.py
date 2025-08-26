from django.db import models

# Create your models here.

from django import forms



class EmployeeRegister(models.Model):
    Name = models.CharField(max_length=20)
    Emp_id = models.CharField(max_length=500)
    Username = models.CharField(max_length=20)
    Password = models.CharField(max_length=20)
    Status = models.BooleanField(default=False)

class Employee(models.Model):
    name = models.CharField(max_length=100)
    # other fields...

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS_CHOICES = [
        ('Not Started', 'Not Started'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]
    STATUS_DESCRIPTION_CHOICES = [
        ('Waiting for Approval', 'Waiting for Approval'),
        ('In Review', 'In Review'),
        ('Completed Successfully', 'Completed Successfully'),
    ]

    task_name = models.CharField(max_length=255)
    description = models.TextField()
    due_date = models.DateField()
    assigned_to = models.CharField(max_length=100)
    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default='Not Started')
    status_description = models.CharField(max_length=100, choices=STATUS_DESCRIPTION_CHOICES, default='Waiting for Approval')

    def __str__(self):
        return self.task_name


class Register:
    def __init__(self, name, emp_id, username, password):
        self.name = name
        self.emp_id = emp_id
        self.username = username
        self.password = password


class register(models.Model):
    Name = models.CharField(max_length=20)
    Emp_id = models.CharField(max_length=500)
    Username = models.CharField(max_length=20)
    Password = models.CharField(max_length=20)
    Status = models.BooleanField(default=False)
