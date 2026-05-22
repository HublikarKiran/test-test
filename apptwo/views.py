from django.shortcuts import render
from django.http import HttpResponse



def dashboard(request):
    return HttpResponse("this is apptwo and dashboard function")


def profile(request):
    return render(request, "apptwo/profile.html")