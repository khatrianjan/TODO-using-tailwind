from django.shortcuts import render,redirect
from todoapp.models import Todo
from todoapp.forms import TodoForm
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request,'home.html', {})


def todolist(request):
    #IF data is added
    if request.method=='POST':
        form_data=TodoForm(request.POST or None)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"Task added successfully")
            return redirect('todolist')
        
            #post or django form finished,added
    task_obj= Todo.objects.all()
    context={'task':task_obj}

    return render(request,'todolist.html', context)

def delete_task(request,task_id):
    task = Todo.objects.get(id = task_id)
    task.delete()
    messages.success(request,"Task deleted successfully")
    return redirect('todolist')

def edit_task(request,task_id):
    task_obj= Todo.objects.get(id=task_id)
    if request.method=='POST':
        obj= TodoForm(request.POST or None, instance = task_obj)
        if obj.is_valid():
            obj.save()
            messages.success(request,"Task updated successfully")
            return redirect('todolist')
        messages.error(request,"Error updating task")
    
    context={'task_obj':task_obj}
    return render(request,'edit.html',context)

def contact(request):
    return render(request,'contact.html', {})


def about(request):
    return render(request,'about.html', {})

def complete_task(request,task_id):
    task_obj= Todo.objects.get(id=task_id)
    task_obj.is_completed=True
    task_obj.save()
    messages.success(request,"status changed successfully")
    return redirect('todolist')
def pending_task(request,task_id):
    task_obj= Todo.objects.get(id=task_id)
    task_obj.is_completed=False
    task_obj.save()
    messages.success(request,"status changed successfully")
    return redirect('todolist')