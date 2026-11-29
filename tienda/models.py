from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "categorías"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Planta(models.Model):
    LUZ = [("sol", "Sol directo"), ("media", "Luz media"), ("sombra", "Sombra")]

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="plantas")
    nombre = models.CharField(max_length=100)
    nombre_cientifico = models.CharField(max_length=100, blank=True)
    descripcion = models.TextField()
    luz = models.CharField(max_length=10, choices=LUZ, default="media")
    riego = models.CharField("riego", max_length=80, help_text="Ej. 1 vez por semana")
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    existencias = models.PositiveIntegerField(default=0)
    destacada = models.BooleanField(default=False)
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

    @property
    def disponible(self):
        return self.existencias > 0


class Pedido(models.Model):
    ESTADOS = [("nuevo", "Nuevo"), ("listo", "Listo para recoger"), ("entregado", "Entregado")]

    planta = models.ForeignKey(Planta, on_delete=models.PROTECT, related_name="pedidos")
    cliente = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    cantidad = models.PositiveIntegerField(default=1)
    estado = models.CharField(max_length=10, choices=ESTADOS, default="nuevo")
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.cantidad} × {self.planta} para {self.cliente}"
