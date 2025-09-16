# Create your views here.
from http import client
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login

def accueil(request):
    if request.method == 'POST':
        numero = request.POST.get('numero')
        password = request.POST.get('password')
        user = authenticate(request, username=numero, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Numéro ou mot de passe incorrect.')
            return render(request, 'accueil/dashboard.html')
    else:
        return render(request, 'accueil/accueil.html')

def dashboard_view(request):
    return render(request, 'accueil/dashboard.html')

def res_view(request):
    return render(request, 'accueil/res.html')

def his_view(request):
    return render(request, 'accueil/his.html') 

def cc_view(request):
    return render(request,'accueil/cc.html')  

def rr_view(request):
    return render(request, 'accueil/rr.html')

def tk_view(request):
    return render(request, 'accueil/tk.html')


def formulaire_view(request):
    if request.method == 'POST':
        # Récupération des données du formulaire HTML
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        

        # Validation simple
        if nom and email:
            # Création et sauvegarde de l'instance
            nouvel_utilisateur = client(
                nom=nom,
                email=email,
                telephone=telephone,
            )
            nouvel_utilisateur.save()
            
            return redirect('succes')
        
        # Si la validation échoue, réafficher le formulaire avec les erreurs
        return render(request, 'accueil/tk.html', {
            'erreur': 'Veuillez remplir tous les champs obligatoires',
            'valeurs': request.POST
        })
    
    # Méthode GET - afficher le formulaire vide
    return render(request, 'accueil/tk.html')

def succes_view(request):
    return render(request, 'accueil/tk.html')

