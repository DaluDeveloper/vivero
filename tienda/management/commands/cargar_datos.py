from django.core.management.base import BaseCommand

from tienda.models import Categoria, Planta

DATOS = {
    "Suculentas": [
        ("Echeveria elegans", "Echeveria elegans", "Roseta azulada que casi no pide cuidados. Ideal para ventanas con sol.", "sol", "Cada 10 días", 65, 24, True),
        ("Sábila", "Aloe vera", "Para la cocina o el baño: sus hojas sirven para quemaduras leves.", "sol", "Cada 2 semanas", 80, 15, False),
        ("Cola de burro", "Sedum morganianum", "Tallos colgantes que lucen en macetas altas o repisas.", "media", "Cada 2 semanas", 120, 0, False),
    ],
    "Interior": [
        ("Pothos", "Epipremnum aureum", "Crece en casi cualquier rincón y se propaga fácil en agua.", "media", "1 vez por semana", 95, 30, False),
        ("Lengua de suegra", "Dracaena trifasciata", "Aguanta poca luz y olvidos de riego.", "sombra", "Cada 2 semanas", 140, 12, False),
        ("Monstera", "Monstera deliciosa", "Hojas grandes con cortes. Necesita espacio y luz filtrada.", "media", "1 vez por semana", 380, 6, False),
    ],
    "Hierbas": [
        ("Albahaca", "Ocimum basilicum", "Lista para cortar. Pellizca las puntas para que ramifique.", "sol", "Cada 2 días", 45, 40, False),
        ("Hierbabuena", "Mentha spicata", "Crece rápido; mejor sola en su maceta.", "media", "Cada 3 días", 40, 35, False),
        ("Romero", "Salvia rosmarinus", "Arbusto aromático que prefiere sol y poca agua.", "sol", "1 vez por semana", 70, 18, False),
    ],
}


class Command(BaseCommand):
    help = "Carga categorías y plantas de ejemplo"

    def handle(self, *args, **opts):
        for nombre, plantas in DATOS.items():
            cat, _ = Categoria.objects.get_or_create(nombre=nombre, defaults={"slug": nombre.lower()})
            for n, cient, desc, luz, riego, precio, stock, dest in plantas:
                Planta.objects.get_or_create(nombre=n, defaults=dict(
                    categoria=cat, nombre_cientifico=cient, descripcion=desc, luz=luz,
                    riego=riego, precio=precio, existencias=stock, destacada=dest))
        self.stdout.write(self.style.SUCCESS(f"{Planta.objects.count()} plantas en la base de datos"))
