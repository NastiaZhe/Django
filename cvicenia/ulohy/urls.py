from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('ahoj/', views.ahoj, name='ahoj' ), 
    path("o-mne", views.o_mne, name="o_mne"),
    path("rozvrh/", views.rozvrh, name="rozvrh"),
    path("pozdrav/", views.pozdrav, name="pozdrav"),
]