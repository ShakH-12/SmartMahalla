from django.shortcuts import render


def index(request):
    return render(request, 'index.html')

def auth(request):
    return render(request, 'auth.html')

def map(request):
    return render(request, 'map.html')

def add_coordinates(request):
    return render(request, 'add_coordinates.html')