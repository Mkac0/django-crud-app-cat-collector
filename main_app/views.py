from django.shortcuts import render
from .models import Cat
from django.http import HttpResponse    # Import HttpResponse to send text-based responses

def home(request):  # Define the home view function
    # return HttpResponse('<h1>Hello ᓚᘏᗢ</h1>')   # Send a simple HTML response
    return render(request, 'home.html')

def about(request):
    # return HttpResponse('<h1>About the Cat Collector</h1>')
    return render(request, 'about.html')

def cat_index(request):
    cats = Cat.objects.all()
    return render(request, 'cats/index.html', {'cats': cats})