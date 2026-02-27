from django.urls import path

from . import views

app_name = "portal"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("categoria/<slug:slug>/", views.CategoriaDetailView.as_view(), name="categoria_detail"),
    path("servicio/<int:pk>/", views.ServicioDetailView.as_view(), name="servicio_detail"),
    path("servicio/nuevo/", views.ServicioCreateView.as_view(), name="servicio_create"),
    path("servicio/<int:pk>/editar/", views.ServicioUpdateView.as_view(), name="servicio_update"),
    path("servicio/<int:pk>/eliminar/", views.ServicioDeleteView.as_view(), name="servicio_delete"),
]
