from django.http import HttpResponse
from django.shortcuts import render
def home(request):
  #return HttpResponse("hello this is the django home page")
  return render(request, 'index.html')

def about(request):
 #return HttpResponse("hello this is the about page")
  return render(request, 'about.html')

def contact(request):
  #return HttpResponse("hello this is the contact page")
  return render(request, 'contact.html')