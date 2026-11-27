from django import forms

from . import models


class FormularioInmuebles(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nombre, campo in self.fields.items():
            if nombre == "habilitado":
                campo.label = "Habilitado"
            if isinstance(campo, forms.DateTimeField):
                campo.widget = forms.DateTimeInput(format="%Y-%m-%dT%H:%M:%S", attrs={"type": "datetime-local", "step": 1})
            elif isinstance(campo, forms.DateField):
                campo.widget = forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})
            elif nombre in ("descripcion", "observaciones", "comentarios", "motivo"):
                campo.widget = forms.Textarea(attrs={"rows": 3})
            campo.widget.attrs["class"] = "control"
            if isinstance(campo.widget, (forms.TextInput, forms.Textarea)):
                campo.widget.attrs["placeholder"] = str(campo.label)


class PaisForm(FormularioInmuebles):
    class Meta:
        model = models.Pais
        fields = [
            "nombre", "nacionalidad", "iso_2", "iso_3", "habilitado",
        ]


class RegionForm(FormularioInmuebles):
    class Meta:
        model = models.Region
        fields = [
            "codigo", "region", "habilitado",
        ]


class ProvinciaForm(FormularioInmuebles):
    class Meta:
        model = models.Provincia
        fields = [
            "codigo", "provincia", "region", "habilitado",
        ]


class ComunaForm(FormularioInmuebles):
    class Meta:
        model = models.Comuna
        fields = [
            "codigo", "comuna", "provincia", "habilitado",
        ]


class DireccionForm(FormularioInmuebles):
    class Meta:
        model = models.Direccion
        fields = [
            "comuna", "calle", "numero", "departamento", "habilitado",
        ]


class InmobiliariaForm(FormularioInmuebles):
    class Meta:
        model = models.Inmobiliaria
        fields = [
            "nombre", "razon_social", "rut", "web", "correo", "telefono", "direccion",
            "habilitado",
        ]


class TipoInmuebleForm(FormularioInmuebles):
    class Meta:
        model = models.TipoInmueble
        fields = [
            "tipo", "descripcion", "habilitado",
        ]


class TipoOperacionForm(FormularioInmuebles):
    class Meta:
        model = models.TipoOperacion
        fields = [
            "operacion", "descripcion", "habilitado",
        ]


class EstadoInmuebleForm(FormularioInmuebles):
    class Meta:
        model = models.EstadoInmueble
        fields = [
            "estado", "descripcion", "habilitado",
        ]


class CaracteristicaForm(FormularioInmuebles):
    class Meta:
        model = models.Caracteristica
        fields = [
            "nombre", "descripcion", "habilitado",
        ]


class PropietarioForm(FormularioInmuebles):
    class Meta:
        model = models.Propietario
        fields = [
            "nombre", "rut", "correo", "telefono", "nacionalidad", "fecha_nacimiento",
            "direccion", "habilitado",
        ]


class AgenteForm(FormularioInmuebles):
    class Meta:
        model = models.Agente
        fields = [
            "nombre", "rut", "codigo_agente", "correo", "telefono", "inmobiliaria",
            "fecha_contratacion", "habilitado",
        ]


class ClienteForm(FormularioInmuebles):
    class Meta:
        model = models.Cliente
        fields = [
            "nombre", "rut", "correo", "telefono", "nacionalidad", "fecha_nacimiento",
            "direccion", "habilitado",
        ]


class InmuebleForm(FormularioInmuebles):
    class Meta:
        model = models.Inmueble
        fields = [
            "codigo", "titulo", "descripcion", "tipo_inmueble", "tipo_operacion", "estado",
            "inmobiliaria", "propietario", "agente_encargado", "direccion", "precio",
            "gastos_comunes", "superficie_total", "superficie_construida", "habitaciones",
            "banos", "estacionamientos", "bodegas", "habilitado",
        ]


class InmuebleCaracteristicaForm(FormularioInmuebles):
    class Meta:
        model = models.InmuebleCaracteristica
        fields = [
            "inmueble", "caracteristica", "detalle", "habilitado",
        ]


class VisitaForm(FormularioInmuebles):
    class Meta:
        model = models.Visita
        fields = [
            "inmueble", "agente", "cliente", "fecha_visita", "comentarios", "estado_visita",
            "habilitado",
        ]


class HistorialEstadoInmuebleForm(FormularioInmuebles):
    class Meta:
        model = models.HistorialEstadoInmueble
        fields = [
            "inmueble", "estado_anterior", "estado_nuevo", "agente", "motivo",
        ]


class OperacionContratoForm(FormularioInmuebles):
    class Meta:
        model = models.OperacionContrato
        fields = [
            "inmueble", "cliente", "agente", "tipo_operacion", "monto_final",
            "observaciones", "habilitado",
        ]
