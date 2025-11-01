
from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(re)

def about(request):
    return HttpResponse("<h4>Side of about us</h4>")
