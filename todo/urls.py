# todo/urls.py
from django.urls import path 
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register_view, name='register'), 
    path('login/', views.login_view, name='login'), 
    path('logout/', views.logout_view, name='logout'),


    # CRUD
    path('', views.task_list, name='task-list'), 
    path('task/<int:pk>/', views.task_detail, name='task-detail'), 
    path('create/', views.task_create, name='task-create'), 
    path('update/<int:pk>/', views.task_update, name='task-update'), 
    path('delete/<int:pk>/', views.task_delete, name='task-delete'),





     

]