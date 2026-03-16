from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import ServicioForm, AfiliadoQuickForm, CategoriaQuickForm, DependenciaQuickForm
from .models import Categoria, Servicio, Afiliado, Dependencia


# ─── Public Views ─────────────────────────────────────────────────────────────

class HomeView(ListView):
    model = Servicio
    template_name = "portal/home.html"
    context_object_name = "servicios"
    paginate_by = 12

    def get_queryset(self):
        qs = Servicio.objects.filter(activo=True).select_related(
            "afiliado", "categoria", "afiliado__dependencia"
        )
        q = self.request.GET.get("q", "").strip()
        categoria_slug = self.request.GET.get("categoria", "").strip()

        if q:
            qs = qs.filter(
                Q(nombre_emprendimiento__icontains=q)
                | Q(descripcion__icontains=q)
                | Q(afiliado__nombre__icontains=q)
                | Q(afiliado__apellido__icontains=q)
                | Q(categoria__nombre__icontains=q)
            )
        if categoria_slug:
            qs = qs.filter(categoria__slug=categoria_slug)

        return qs.order_by("-destacado", "nombre_emprendimiento")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categorias"] = Categoria.objects.all()
        ctx["query"] = self.request.GET.get("q", "")
        ctx["categoria_activa"] = self.request.GET.get("categoria", "")
        ctx["total"] = self.get_queryset().count()
        return ctx


class CategoriaDetailView(ListView):
    model = Servicio
    template_name = "portal/categoria_detail.html"
    context_object_name = "servicios"
    paginate_by = 12

    def get_queryset(self):
        return Servicio.objects.filter(
            activo=True, categoria__slug=self.kwargs["slug"]
        ).select_related("afiliado", "categoria", "afiliado__dependencia")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categoria"] = Categoria.objects.get(slug=self.kwargs["slug"])
        ctx["categorias"] = Categoria.objects.all()
        return ctx


class ServicioDetailView(DetailView):
    model = Servicio
    template_name = "portal/servicio_detail.html"
    context_object_name = "servicio"

    def get_queryset(self):
        return super().get_queryset().select_related(
            "afiliado", "categoria", "afiliado__dependencia"
        )


# ─── Management Views (Login Required) ───────────────────────────────────────

class ServicioCreateView(LoginRequiredMixin, CreateView):
    model = Servicio
    form_class = ServicioForm
    template_name = "portal/servicio_form.html"
    success_url = reverse_lazy("portal:home")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["dependencias_list"] = Dependencia.objects.all()
        return ctx


class ServicioUpdateView(LoginRequiredMixin, UpdateView):
    model = Servicio
    form_class = ServicioForm
    template_name = "portal/servicio_form.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["dependencias_list"] = Dependencia.objects.all()
        return ctx

    def get_success_url(self):
        return self.object.get_absolute_url()


class ServicioDeleteView(LoginRequiredMixin, DeleteView):
    model = Servicio
    template_name = "portal/servicio_confirm_delete.html"
    success_url = reverse_lazy("portal:home")


# ─── Quick Create AJAX Views ───────────────────────────────────────────────

class AfiliadoQuickCreateView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        form = AfiliadoQuickForm(request.POST)
        if form.is_valid():
            afiliado = form.save()
            return JsonResponse({
                "id": afiliado.pk,
                "text": str(afiliado)
            }, status=201)
        return JsonResponse({"errors": form.errors}, status=400)


class CategoriaQuickCreateView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        form = CategoriaQuickForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            return JsonResponse({
                "id": categoria.pk,
                "text": str(categoria)
            }, status=201)
        return JsonResponse({"errors": form.errors}, status=400)


class DependenciaQuickCreateView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        form = DependenciaQuickForm(request.POST)
        if form.is_valid():
            dependencia = form.save()
            return JsonResponse({
                "id": dependencia.pk,
                "text": str(dependencia)
            }, status=201)
        return JsonResponse({"errors": form.errors}, status=400)
