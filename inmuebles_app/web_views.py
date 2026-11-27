from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from . import forms


# Cada entrada conecta una sección del menú con su formulario y modelo.
SECCIONES = [
    ("paises", "Países", forms.PaisForm),
    ("regiones", "Regiones", forms.RegionForm),
    ("provincias", "Provincias", forms.ProvinciaForm),
    ("comunas", "Comunas", forms.ComunaForm),
    ("direcciones", "Direcciones", forms.DireccionForm),
    ("inmobiliarias", "Inmobiliarias", forms.InmobiliariaForm),
    ("tipos-inmueble", "Tipos de inmueble", forms.TipoInmuebleForm),
    ("tipos-operacion", "Tipos de operación", forms.TipoOperacionForm),
    ("estados-inmueble", "Estados de inmueble", forms.EstadoInmuebleForm),
    ("caracteristicas", "Características", forms.CaracteristicaForm),
    ("propietarios", "Propietarios", forms.PropietarioForm),
    ("agentes", "Agentes", forms.AgenteForm),
    ("clientes", "Clientes", forms.ClienteForm),
    ("inmuebles", "Inmuebles", forms.InmuebleForm),
    ("inmuebles-caracteristicas", "Características por inmueble", forms.InmuebleCaracteristicaForm),
    ("visitas", "Visitas", forms.VisitaForm),
    ("historial-estados", "Historial de estados", forms.HistorialEstadoInmuebleForm),
    ("operaciones", "Contratos y operaciones", forms.OperacionContratoForm),
]


class Panel(LoginRequiredMixin, TemplateView):
    template_name = "gestion/panel.html"
    extra_context = {"secciones": SECCIONES}


class PantallaEntidad(LoginRequiredMixin):
    recurso = ""
    titulo = ""

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto.update(titulo=self.titulo, lista=self.recurso + "-lista",
                        crear=self.recurso + "-crear", detalle=self.recurso + "-detalle",
                        editar=self.recurso + "-editar", eliminar=self.recurso + "-eliminar")
        return contexto

    def get_success_url(self):
        return reverse(self.recurso + "-lista")


class Listado(PantallaEntidad, ListView):
    template_name = "gestion/lista.html"
    ordering = "pk"
    paginate_by = 30

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["es_listado"] = True
        return contexto


class Detalle(PantallaEntidad, DetailView):
    template_name = "gestion/detalle.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        campos = []
        for campo in self.model._meta.fields:
            etiqueta = "Habilitado" if campo.name == "habilitado" else campo.verbose_name
            valor = getattr(self.object, campo.name)
            if isinstance(valor, bool):
                valor = "Sí" if valor else "No"
            campos.append((etiqueta, valor))
        contexto["campos"] = campos
        return contexto


class Crear(PantallaEntidad, CreateView):
    template_name = "gestion/formulario.html"


class Editar(PantallaEntidad, UpdateView):
    template_name = "gestion/formulario.html"


class Eliminar(PantallaEntidad, DeleteView):
    template_name = "gestion/eliminar.html"
