# from django.shortcuts import render,redirect,get_object_or_404
# from django.contrib.auth.decorators import login_required 
# from django.contrib.auth import login, logout, authenticate 
# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
# from django.contrib import messages 


# from .models import Task 
# from .forms import TaskForm 

# # Create your views here.


# # --- AUTHENTICATION VIEWS --- 
# def register_view(request): 
#      if request.user.is_authenticated:
#            return redirect('task-list')
#      if request.method=='POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#              user=form.save()
#              login(request, user) # Log them in immediately after registering
#              return redirect('task-list')
#         else:
#             form = UserCreationForm() 

#         return render(request, 'todo/register.html', {'form': form})
     
# def login_view(request):
#     if request.user.is_authenticated:
#         return redirect('task-list') 

#     if request.method == 'POST': 
#         form = AuthenticationForm(request, data=request.POST)
#         if form.is_valid():
#              user = form.get_user() 
#              login(request, user) 
#              return redirect('task-list')
#         else:
#               form = AuthenticationForm()
#         return render(request, 'todo/login.html', {'form': form})
    
# def logout_view(request):
#       logout(request) 
#       return redirect('login')

# # --- CRUD VIEWS --- 

# @login_required(login_url='login') 
# def task_list(request): 
#     # Only show tasks created by the logged-in user
#      tasks = Task.objects.filter(user=request.user) 
#      context = {'tasks': tasks} 
#      return render(request, 'todo/task_list.html', context)

# @login_required(login_url='login') 
# def task_detail(request, pk): 
#        # We use user=request.user to ensure they can't view other people's tasks by guessing the ID 
#     task = get_object_or_404(Task, id=pk, user=request.user) 
#     context = {'task': task} 
#     return render(request, 'todo/task_detail.html', context) 

# @login_required(login_url='login') 
# def task_create(request): 
#     if request.method == 'POST':
#         form = TaskForm(request.POST) 
#         if form.is_valid():
#               task = form.save(commit=False) # Pause saving 
#               task.user = request.user       # Attach the user 
#               task.save()                    # Save to DB 
#               return redirect('task-list')
#         else:
#                form = TaskForm()


#         context = {'form': form}
#         return render(request, 'todo/task_form.html', context)
    
# @login_required(login_url='login') 
# def task_update(request, pk):
#     task = get_object_or_404(Task, id=pk, user=request.user)

#     if request.method == 'POST':
#             form = TaskForm(request.POST, instance=task) # Pass the instance to update
#             if form.is_valid():
#                  form.save()
#                  return redirect('task-list') 
#     else:
#          form = TaskForm(instance=task) # Pre-fill form with existing data
                     
#     context = {'form': form} 
#     return render(request, 'todo/task_form.html', context)


# @login_required(login_url='login')
# def task_delete(request,pk):
#     task = get_object_or_404(Task, id=pk, user=request.user)

#     if request.method=="POST":
#          task.delete()
#          return redirect('task-list')
     
#     context= {'task': task}
#     return render(request, 'todo/task_delete.html', context)

               





     
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from .models import Task
from .forms import TaskForm


# ---------------- AUTH VIEWS ----------------

def register_view(request):
    if request.user.is_authenticated:
        return redirect('task-list')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task-list')
    else:
        form = UserCreationForm()

    return render(request, 'todo/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('task-list')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('task-list')
    else:
        form = AuthenticationForm()

    return render(request, 'todo/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- TASK CRUD VIEWS ----------------

@login_required(login_url='login')
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'todo/task_list.html', {'tasks': tasks})


@login_required(login_url='login')
def task_detail(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    return render(request, 'todo/task_detail.html', {'task': task})


@login_required(login_url='login')
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task-list')
    else:
        form = TaskForm()

    return render(request, 'todo/task_form.html', {'form': form})


@login_required(login_url='login')
def task_update(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task-list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'todo/task_form.html', {'form': form})


@login_required(login_url='login')
def task_delete(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('task-list')

    return render(request, 'todo/task_delete.html', {'task': task})


         
     
     
             
              
        
               
           
      
     
    
           

           

    

