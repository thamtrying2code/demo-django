from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("Bonjour depuis mon PaaS Proxmox (Django) !")


urlpatterns = [path("", home)]
