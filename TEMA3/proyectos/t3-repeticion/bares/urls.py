from django.urls import path

from . import views

urlpatterns = [
    path("", views.portada, name="portada"),
    path("bares/", views.listado, name="listado"),
    path("bares/buscar/", views.buscar, name="buscar"),
    path("inspector/", views.inspector, name="inspector"),
    # Lo de <int:pk> es para que sea un numero y que sea la variable pk
    path("bares/<int:pk>/", views.detalle, name="detalle"),
    path("bares/<int:pk>/plato/", views.plato, name="plato"),
    path("bares/sugerir/", views.sugerir, name="sugerir"),
    path("bares/sugerir/gracias/", views.sugerencia_enviada, name="sugerir"),
    path("bares/barrio/", views.elegir_barrio, name="elegir_barrio"),
]