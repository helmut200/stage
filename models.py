from django.db import models

# Create your models here.
# models.py

from django.db import models

# Supposons que vous ayez une table existante pour enregistrer les informations
class Utilisateur(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    def __str__(self):
        return self.nom

    