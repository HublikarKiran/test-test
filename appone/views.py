from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, 'appone/home.html')


def about(request):
    return render(request, "appone/about.html")


def contact(request):
    return render(request, "appone/contact.html")
