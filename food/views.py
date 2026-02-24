from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Friedrice(request):
    return HttpResponse('<marquee><h1>i have ordered one spicy fried rice</h1></marquee>')
