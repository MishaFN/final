from django.shortcuts import render,redirect
from .models import Tasks
from .forms import TaskForms

def homepage(request):
    tasks = Tasks.objects.all()
    forms = TaskForms
    if request.method == 'POST':
        forms = TaskForms(request.POST)
        if forms.is_valid():
            forms.save()
        return redirect('homepage')
    context = {
        'tasks':tasks,
        'form':forms
    }
    return render(request,'home.html',context)