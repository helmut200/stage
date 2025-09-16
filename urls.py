from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('accueil/', views.accueil, name='accueil'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('res/', views.res_view, name='res'),
    path('his/',views.his_view, name='his'),
    path('cc/',views.cc_view, name='cc'),
    path('tk/',views.tk_view,name='tk'),
    path('rr/', views.rr_view, name='rr'),
]


