from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def portada(request):
    return HttpResponse(
        "<h1>Bares</h1>"
        "<p>What sup my fellow costumers</p>"
    )

def listado(request):
    return HttpResponse("Aquí irá el listado de bares")