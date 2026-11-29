from django.contrib import messages
from django.db import transaction
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PedidoForm
from .models import Categoria, Planta


def inicio(request):
    plantas = Planta.objects.select_related("categoria")
    categoria = request.GET.get("categoria")
    q = request.GET.get("q", "").strip()

    if categoria:
        plantas = plantas.filter(categoria__slug=categoria)
    if q:
        plantas = plantas.filter(Q(nombre__icontains=q) | Q(nombre_cientifico__icontains=q))

    return render(request, "tienda/inicio.html", {
        "plantas": plantas,
        "categorias": Categoria.objects.all(),
        "categoria_actual": categoria,
        "q": q,
        "destacada": Planta.objects.filter(destacada=True, existencias__gt=0).first(),
    })


def detalle(request, pk):
    planta = get_object_or_404(Planta.objects.select_related("categoria"), pk=pk)

    if request.method == "POST":
        form = PedidoForm(request.POST, planta=planta)
        if form.is_valid():
            with transaction.atomic():
                pedido = form.save(commit=False)
                pedido.planta = planta
                pedido.save()
                # Descuenta existencias directamente en la base de datos
                Planta.objects.filter(pk=planta.pk).update(existencias=F("existencias") - pedido.cantidad)
            messages.success(request, f"Apartamos {pedido.cantidad} × {planta.nombre} a nombre de {pedido.cliente}. Te avisamos por teléfono cuando esté lista.")
            return redirect("detalle", pk=planta.pk)
    else:
        form = PedidoForm(planta=planta)

    return render(request, "tienda/detalle.html", {"planta": planta, "form": form})
