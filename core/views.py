from django.shortcuts import render
from .models import Alumni

def home(request):
    data = Alumni.objects.all()
    return render(request, 'home.html', {'data': data})