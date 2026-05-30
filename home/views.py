from django.shortcuts import render
from django.template import loader
from django.http import HttpResponse
# Create your views here.
from .forms import SimpleForm
from django.conf import settings
import random
from django.views.decorators.csrf import csrf_exempt
def home(request):
    template = loader.get_template("home/myhome.html")
    return HttpResponse(template.render())
#We are defining another function which will returns some  values to template
def send(request):
    template = loader.get_template("home/show.html")
    message = {
        "firstName":"John",
        "lastName":"Doe",
        "salaryInfo":{
            "basic":12000,
            "HRA":0.02,
            "TDS":0.01,
            "DA":0.02
        },
        "AccountInfo":{
            "account_no":[44445677888,55567688666],
            "bank_name":['SBI',"ICICI"],
            "branches":['Kolkata','Howrah']
        },
        "contactInfo":{
            "phone":"7003959558",
            "e-mail":"john.doe@gmail.com"
        },
        "address":{
            "state":"WB",
            "city":"Kolkata",
            "pincode":712235
        }
    }
    DA= message["salaryInfo"]['basic'] * message["salaryInfo"]['DA']
    message["salaryInfo"]['DA']=DA
    #This is where we are binding value and sending through request
    return HttpResponse(template.render(message,request))
def sendUsersInfo(request):
    template = loader.get_template("home/users.html")
    #List of dictionaries
    users = [
        {"id":1,"name":"John","age":33,"address":{"state":"WB","city":"Kolkata","pincode":"123654"},"phones":['1134','4125']},
        {"id":2,"name":"Smith","age":25,"address":{"state":"WB","city":"Saltlake","pincode":"745896"},"phones":['36958','1236']},
        {"id":3,"name":"Ana","age":23,"address":{"state":"WB","city":"Howrah","pincode":"741258"},"phones":['7896','4563']},
        {"id":4,"name":"Diana","age":26,"address":{"state":"MAHARASTRA","city":"Mumbai","pincode":"987456"},"phones":['1478','8523']}
    ]
    context = {
        'users':users
    }
    return HttpResponse(template.render(context,request))
def sendNumber(request):
    template = loader.get_template("home/calc.html")
    params = {
        "x":100,
        "m":22,
        "n":22
    }
    return HttpResponse(template.render(params,request))
@csrf_exempt
def form_view(request):
    template = loader.get_template("home/signup.html")
    context={} #Empty Dictionary
    context['myform'] = SimpleForm()
    return HttpResponse(template.render(context,request))
@csrf_exempt
def submit(request):
    if request.method == 'POST':
        myform = SimpleForm(request.POST,request.FILES)
        if(myform.is_valid()):
            file = request.FILES['file']
            fileName= "image-"+str(random.randint(1000,9999))+"-"+file.name
            with open("uploads/"+fileName,"wb+") as destination:
                for chunk in file.chunks():
                    destination.write(chunk)
            message = {
            'name' : myform.cleaned_data['firstName'] + " "+myform.cleaned_data['lastName'],
            'gender':myform.cleaned_data['gender'],
            'addr':{
                'city':myform.cleaned_data['city'],
                'address': myform.cleaned_data['address']
            },
            'profile_pic':f'{settings.MEDIA_URL}{fileName}'
        }
            template = loader.get_template("home/signup.html")
            return HttpResponse(template.render({'message':message},request))
        else:
            #We need to return server side errors to home/signup.html page.
            template = loader.get_template("home/signup.html")
            return HttpResponse(template.render({"myform":myform},request))