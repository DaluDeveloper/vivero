from django import forms
from .models import Pedido


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["cliente", "telefono", "cantidad"]
        labels = {"cliente": "Tu nombre", "telefono": "Teléfono", "cantidad": "Cantidad"}

    def __init__(self, *args, planta=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.planta = planta
        self.fields["cantidad"].widget.attrs.update({"min": 1, "max": planta.existencias if planta else 1})

    def clean_cantidad(self):
        cantidad = self.cleaned_data["cantidad"]
        if cantidad < 1:
            raise forms.ValidationError("Pide al menos una planta.")
        if self.planta and cantidad > self.planta.existencias:
            raise forms.ValidationError(f"Solo quedan {self.planta.existencias} disponibles.")
        return cantidad
