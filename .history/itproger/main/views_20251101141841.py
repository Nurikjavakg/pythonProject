
from django.shortcuts import render

def index(request):
    return render(request, 'main/index.html', {'title': 'main page2'})

def about(request):
    return render(request, 'main/about.html')
