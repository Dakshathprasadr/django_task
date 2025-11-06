# Create your views here.
from django.shortcuts import render
from .models import Greeting

def index(request):
    greetings = Greeting.objects.all().order_by('-created_at')
    return render(request, 'hello/index.html', {'greetings': greetings})
