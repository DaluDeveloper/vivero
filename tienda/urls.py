from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("planta/<int:pk>/", views.detalle, name="detalle"),
]
