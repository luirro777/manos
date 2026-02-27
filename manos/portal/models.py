from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Dependencia(models.Model):
    nombre = models.CharField(max_length=200, unique=True, verbose_name="Dependencia / Facultad")
    slug = models.SlugField(max_length=220, unique=True, blank=True)

    class Meta:
        verbose_name = "Dependencia"
        verbose_name_plural = "Dependencias"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)


class Categoria(models.Model):
    nombre = models.CharField(max_length=120, unique=True, verbose_name="Categoría")
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    icono = models.CharField(
        max_length=80,
        blank=True,
        help_text="Clase de Font Awesome, ej: fa-solid fa-utensils",
        verbose_name="Ícono (Font Awesome)",
    )
    orden = models.PositiveSmallIntegerField(default=0, verbose_name="Orden de aparición")

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["orden", "nombre"]

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("portal:categoria_detail", kwargs={"slug": self.slug})


class Afiliado(models.Model):
    apellido = models.CharField(max_length=120, verbose_name="Apellido")
    nombre = models.CharField(max_length=120, verbose_name="Nombre")
    legajo = models.CharField(max_length=40, blank=True, verbose_name="Legajo")
    email = models.EmailField(blank=True, verbose_name="Correo electrónico")
    dependencia = models.ForeignKey(
        Dependencia,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="afiliados",
        verbose_name="Dependencia",
    )

    class Meta:
        verbose_name = "Afiliado"
        verbose_name_plural = "Afiliados"
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"


class Servicio(models.Model):
    afiliado = models.ForeignKey(
        Afiliado,
        on_delete=models.CASCADE,
        related_name="servicios",
        verbose_name="Afiliado",
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="servicios",
        verbose_name="Categoría",
    )
    nombre_emprendimiento = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Nombre del emprendimiento / negocio",
    )
    descripcion = models.TextField(verbose_name="Descripción del servicio")
    contacto = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="Contacto (teléfono, email, web)",
    )
    ubicacion = models.CharField(max_length=300, blank=True, verbose_name="Ubicación")
    redes_sociales = models.TextField(
        blank=True,
        verbose_name="Redes sociales / Links",
    )
    destacado = models.BooleanField(default=False, verbose_name="Destacado")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_alta = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de alta")
    fecha_modificacion = models.DateTimeField(auto_now=True, verbose_name="Última modificación")

    class Meta:
        verbose_name = "Servicio / Producto"
        verbose_name_plural = "Servicios / Productos"
        ordering = ["-destacado", "nombre_emprendimiento"]

    def __str__(self):
        return self.nombre_emprendimiento or str(self.afiliado)

    def get_absolute_url(self):
        return reverse("portal:servicio_detail", kwargs={"pk": self.pk})
