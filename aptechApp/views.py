from django.shortcuts import render

# Create your views here.

def Index(request):
    return render(request, "aptechApp/Home.html")

def About(request):
    return render(request, "aptechApp/About.html")

def Contact(request):
    return render(request, "aptechApp/Contact.html")

def Service(request):
    return render(request, "aptechApp/Service.html")

def Feedback(request):
    return render(request, "aptechApp/Feedback.html")
