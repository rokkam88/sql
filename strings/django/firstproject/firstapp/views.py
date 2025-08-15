from django.shortcuts import render
from django.http import HttpResponse

import datetime
# Create your views here.
def display(request):
    time=datetime.datetime.now()
    msg="<h1>hello friends good morning !!!!!</h1>"
    msg +="<h1>now server time is::" +str(time) + "</h2>"
    return HttpResponse(msg)