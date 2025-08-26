from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.shortcuts import render
from .models import EmployeeRegister, Employee  # Ensure this is the correct model
from .models import Task
from django.http import JsonResponse
from django.contrib import messages
from .models import register, Employee
from django.contrib import messages
from .models import Register  # Ensure Register is the correct model
from .models import Task
from datetime import datetime


def dashboard(request):
    return render(request, 'dashboard.html')


def registerpage(request):
    if request.method == 'POST':
        # Get form data
        getname = request.POST.get('name')
        getemp_id = request.POST.get('emp_id')
        getusername = request.POST.get('username')
        getpassword = request.POST.get('password')

        # Check if employee ID or username already exists
        if register.objects.filter(Emp_id=getemp_id).exists():
            messages.error(request, "Employee with this ID is already registered!")
        elif register.objects.filter(Username=getusername).exists():
            messages.error(request, "Username is already taken. Please choose a different one!")
        else:
            # Create and save new user
            users = register()
            users.Name = getname
            users.Emp_id = getemp_id
            users.Username = getusername
            users.Password = getpassword
            users.save()
            messages.success(request, "Registration successful!")
            return redirect('registerpage')  # Redirect to the same page after successful registration

    return render(request, 'registerpage.html')


def employeeloginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if register.objects.filter(Username=username, Password=password).exists():
            return redirect('employee_task_list')
        else:
            messages.error(request, "Incorrect username or password!")
    return render(request, 'employeeloginpage.html')


def manager_approval(request):
    """
    Renders the manager approval page and handles task addition.
    """
    if request.method == "POST":
        task_name = request.POST.get("task_name")
        description = request.POST.get("description")
        due_date = request.POST.get("due_date")
        assigned_to_name = request.POST.get("assigned_to")  # Get typed name from input

        # Create the task directly without validation
        Task.objects.create(
            task_name=task_name,
            description=description,
            due_date=due_date,
            assigned_to=assigned_to_name,  # Save name directly as string
        )
        return redirect("employee_task_list")  # Redirect after successful task creation

    return render(request, "manager_approval.html")

def employee_task_list(request):
    # Handle the deletion if the 'delete_task' action is triggered
    if request.method == 'POST' and 'delete_task' in request.POST:
        task_id = request.POST.get('task_id')
        try:
            task = Task.objects.get(id=task_id)
            task.delete()  # Permanently delete the task from the database
            return redirect('employee_task_list')  # Redirect to refresh the task list
        except Task.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Task not found'})

    # Handle editing and updating of tasks
    if request.method == 'POST' and 'edit_task' in request.POST:
        task_id = request.POST.get('task_id')
        task_name = request.POST.get('task_name', '').strip()
        description = request.POST.get('description', '').strip()
        due_date_str = request.POST.get('due_date', '').strip()
        assigned_to = request.POST.get('assigned_to', '').strip()

        # Parsing due_date to ensure it's in the correct format (YYYY-MM-DD)
        try:
            due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date() if due_date_str else None
        except ValueError:
            return JsonResponse({'status': 'error', 'message': 'Invalid date format'})

        try:
            task = Task.objects.get(id=task_id)  # Fetch the task
            if task_name:
                task.task_name = task_name  # Update task name
            if description:
                task.description = description  # Update task description
            if due_date:
                task.due_date = due_date  # Update due date
            if assigned_to:
                task.assigned_to = assigned_to  # Update assigned_to
            task.save()  # Save the task
            return redirect('employee_task_list')  # Redirect to refresh the task list
        except Task.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Task not found'})

    # Handle updating the status and status description
    if request.method == 'POST' and 'update_status' in request.POST:
        task_id = request.POST.get('task_id')
        new_status = request.POST.get('status', '').strip()
        new_status_description = request.POST.get('status_description', '').strip()

        try:
            task = Task.objects.get(id=task_id)  # Fetch the task
            if new_status:
                task.status = new_status  # Update status
            if new_status_description:
                task.status_description = new_status_description  # Update status description
            task.save()  # Save the task
            return redirect('employee_task_list')  # Redirect to refresh the task list
        except Task.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Task not found'})

    # Fetch all tasks to display in the template
    tasks = Task.objects.all()

    return render(request, "employee_task_list.html", {"tasks": tasks})



def manager_login(request):
    """
    Renders the manager login page and handles authentication.
    """
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "admin" and password == "1234":
            # Store login session data (e.g., session flag for manager)
            request.session['manager_logged_in'] = True
            return redirect("manager_approval")  # Redirect to manager_approval.html
        else:
            # Invalid credentials
            messages.error(request, "Invalid username or password. Please try again.")

    return render(request, "manager_login.html")


def manager_logout(request):
    """
    Logs out the manager and redirects to the login page.
    """
    if 'manager_logged_in' in request.session:
        del request.session['manager_logged_in']  # Clear the session flag
    messages.success(request, "You have been successfully logged out.")
    return redirect("manager_login")


def manager(request):
    users = register.objects.all()
    context = {'users': users}
    return render(request, 'manager.html', context)



def approve(request,id):
    value = register.objects.get(id=id)
    value.Status = True
    value.save()
    return redirect('manager')

def approved(request):
    details = register.objects.filter(Status=True)
    return render(request,'approvedlist.html',{'data':details})

def reject(request,id):
    return redirect('manager')

def rejected(request):
    details = register.objects.filter(Status=True)
    return render(request,'rejectedlist.html',{'data':details})

def delete(request, id):
    details = register.objects.filter(id=id).delete()
    return redirect('manager')
