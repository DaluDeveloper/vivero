from django.contrib import admin
from .models import Categoria, Pedido, Planta


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("nombre",)}


@admin.register(Planta)
class PlantaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "precio", "existencias", "destacada")
    list_filter = ("categoria", "luz", "destacada")
    search_fields = ("nombre", "nombre_cientifico")
    list_editable = ("precio", "existencias")


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("fecha", "cliente", "planta", "cantidad", "estado")
    list_filter = ("estado",)
    list_editable = ("estado",)
