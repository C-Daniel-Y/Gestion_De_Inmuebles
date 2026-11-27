from django.urls import path

from . import web_views as vistas

urlpatterns = [path("", vistas.Panel.as_view(), name="panel")]

for recurso, titulo, formulario in vistas.SECCIONES:
    opciones = {"model": formulario.Meta.model, "recurso": recurso, "titulo": titulo}
    urlpatterns += [
        path(f"{recurso}/", vistas.Listado.as_view(**opciones), name=f"{recurso}-lista"),
        path(f"{recurso}/crear/", vistas.Crear.as_view(form_class=formulario, **opciones), name=f"{recurso}-crear"),
        path(f"{recurso}/<int:pk>/", vistas.Detalle.as_view(**opciones), name=f"{recurso}-detalle"),
        path(f"{recurso}/<int:pk>/editar/", vistas.Editar.as_view(form_class=formulario, **opciones), name=f"{recurso}-editar"),
        path(f"{recurso}/<int:pk>/eliminar/", vistas.Eliminar.as_view(**opciones), name=f"{recurso}-eliminar"),
    ]
