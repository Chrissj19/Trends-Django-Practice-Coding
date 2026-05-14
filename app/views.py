from django.shortcuts import render
from .models import Member

def index(request):
    members = Member.objects.all()
    context = {'obj': members}
    return render(request, 'index.html', context)
