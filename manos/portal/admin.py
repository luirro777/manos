from django.contrib import admin

from .models import Afiliado, Categoria, Dependencia, Servicio


@admin.register(Dependencia)
class DependenciaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    prepopulated_fields = {"slug": ("nombre",)}


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "orden", "icono")
    list_editable = ("orden",)
    prepopulated_fields = {"slug": ("nombre",)}


@admin.register(Afiliado)
class AfiliadoAdmin(admin.ModelAdmin):
    list_display = ("apellido", "nombre", "legajo", "dependencia", "email")
    list_filter = ("dependencia",)
    search_fields = ("apellido", "nombre", "legajo", "email")


@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = (
        "nombre_emprendimiento",
        "afiliado",
        "categoria",
        "ubicacion",
        "destacado",
        "activo",
        "fecha_alta",
    )
    list_filter = ("categoria", "activo", "destacado", "afiliado__dependencia")
    search_fields = (
        "nombre_emprendimiento",
        "descripcion",
        "afiliado__apellido",
        "afiliado__nombre",
    )
    list_editable = ("destacado", "activo")
    raw_id_fields = ("afiliado",)
    date_hierarchy = "fecha_alta"
