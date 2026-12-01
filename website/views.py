# website/views.py

from django.shortcuts import render

def home(request):
    return render(request, 'website/home.html')

def services(request):
    return render(request, 'website/services.html')

def how_it_works(request):
    return render(request, 'website/how_it_works.html')

def pricing(request):
    return render(request, 'website/pricing.html')

def about(request):
    return render(request, 'website/about.html')