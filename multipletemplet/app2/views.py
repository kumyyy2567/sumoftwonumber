from django.shortcuts import render
# from django.http import HttpResponse
def add_view(request):
    num1 = eval(request.GET.get('num1'))
    num2 = eval(request.GET.get('num2'))
    res  =  num1+num2
    response = render(request,"result.html",context={'result':res,'num1':num1,'num2':num2})
    return response  
def home(request):
    response = render(request,"Home.html",context={})
    return response


# Create your views here.
