from django.shortcuts import render

# Create your views here.
# accounts/views.py
from django.http import HttpResponse

def index(request):
    return HttpResponse("Products app is working.")
