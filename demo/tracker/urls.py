from django.urls import path
from . import views


urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('registerpage/', views.registerpage, name='registerpage'),
    path('employeelog/', views.employeeloginpage, name='employeeloginpage'),
    path('manager_approval/', views.manager_approval, name='manager_approval'),
    path('employee_task_list/', views.employee_task_list, name='employee_task_list'),
    path("manager_login/", views.manager_login, name="manager_login"),
    path("manager_logout/", views.manager_logout, name="manager_logout"),
    path("manager_logout/", views.manager_logout, name="manager_logout"),
    path('manager/', views.manager, name='manager'),
    path('approve/<int:id>/', views.approve),
    path('approved/', views.approved, name='approved'),
    path('reject/<int:id>/', views.reject),
    path('rejected/', views.rejected, name='rejected'),
    path('delete/<int:id>/', views.delete),
]

