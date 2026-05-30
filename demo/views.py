from django.shortcuts import render
from django.http import HttpResponse
from .models import Tasks
from django.template import loader
import random
# Create your views here.
def demo(request):
    return HttpResponse("<h1> This is Demo</h1>")
def showall(request):
    tasks = Tasks.objects.all()
    template = loader.get_template("home/showall.html")
    return HttpResponse(template.render({'tasks':tasks},request))
from django.shortcuts import redirect
from django.contrib import messages
def show(request,tid):
    taskObj=Tasks.objects.filter(task_id=tid)
    template = loader.get_template("home/task.html")
    return HttpResponse(template.render({"task":taskObj},request))
def updateTask(request,tid):
    editTitle=request.POST.get("editTitle")
    editDesc=request.POST.get("editDesc")
    taskObj = Tasks.objects.get(task_id=tid)
    taskObj.title=editTitle
    taskObj.description=editDesc
    taskObj.save()
    messages.success(request,"update_success")
    return redirect("showall")
def deleteTask(request,tid):
    taskObj=Tasks.objects.get(task_id=tid)
    taskObj.delete()
    messages.success(request,"delete_success")
    return redirect("showall")
def submit_handler(request):
    if request.method == 'POST':
        #return HttpResponse("hello",request)
        #We need to save it to the database
        newTask = Tasks(task_id="task-"+str(random.randint(1000,9999)),title=request.POST.get("title"),description=request.POST.get("desc"))
        newTask.save()
        template = loader.get_template("home/showall.html")
        messages.success(request,"success")
        return redirect('showall')
        #return HttpResponse(template.render({"message":"success"},request))