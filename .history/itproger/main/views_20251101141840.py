
from django.shortcuts import render

def index(request):
    return render(request, 'main/index.html', {'title': 'main page'})

def about(request):
    return render(request, 'main/about.html')
