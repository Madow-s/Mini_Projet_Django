from django.shortcuts import render

# Create your views here.

def accueil(request):
    return render(request, 'monapp/accueil.html')

def apropos(request):
    return render(request, 'monapp/apropos.html')

def contact(request):
    return render(request, 'monapp/contact.html')


