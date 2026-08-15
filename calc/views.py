from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return render (request, 'home.html')
def add(request):
    val1 = int(request.POST['num1'])
    val2 = int(request.POST['num2'])
    res = val1 + val2
    return render(request, 'result.html', {'result': res})

def sub(request):
    val1 = int(request.POST['num1'])
    val2 = int(request.POST['num2'])
    res = val1 - val2
    return render(request, 'result.html', {'result': res})

def mul(request):
    val1 = int(request.POST['num1'])
    val2 = int(request.POST['num2'])
    res = val1 * val2
    return render(request, 'result.html', {'result': res})

def div(request):
    val1 = int(request.POST['num1'])
    val2 = int(request.POST['num2'])
    res = val1 / val2
    return render(request, 'result.html', {'result': res})