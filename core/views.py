from django.shortcuts import render

# Create your views here.

def homepage(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def emailtosubs(request):
    return render(request, 'emailtosubscriber.html')

def thankyou(request):
    return render(request, 'thankyou.html')