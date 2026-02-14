from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


# home page a
def home_page(request):
    return HttpResponse("<h1>Home page <h1>")
