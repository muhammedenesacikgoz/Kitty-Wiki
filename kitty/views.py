from django.shortcuts import render
from .models import CatShowroom

def show_kitty(request):
    cats = CatShowroom.objects.all()
    return render(request, "mitty.html", {"cats": cats})