from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def thumsup(request):
    return HttpResponse('after eating friedrice i should drink thumsup')