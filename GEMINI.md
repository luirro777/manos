# GEMINI.md - Proyecto Manos

## Descripción del Proyecto
Este es un portal de servicios desarrollado en Django 4.2 para permitir que los afiliados (de una comunidad o institución) publiquen y gestionen sus emprendimientos y servicios.

## Stack Tecnológico
- **Framework:** Django 4.2 (Python)
- **Base de Datos:** PostgreSQL
- **Servidor (Prod):** Gunicorn
- **Contenedores:** Docker & Docker Compose
- **Front-end:** Django Templates con Font Awesome para íconos.

## Estructura del Código
- El núcleo del sistema reside en la aplicación `portal`.
- Se utilizan **Class-Based Views (CBVs)** de Django para la lógica de visualización y gestión.
- La internacionalización está configurada para `es-ar` (Español - Argentina).
- Las plantillas (templates) se organizan en `manos/templates/portal/`.

## Mandatos y Convenciones
- **Idioma:** Los modelos, nombres de campos (verbose_name) y la documentación interna deben mantenerse en español, siguiendo la convención actual del código.
- **Vistas:** Preferir el uso de CBVs y `LoginRequiredMixin` para vistas protegidas.
- **Modelos:** Siempre incluir `verbose_name` y `verbose_name_plural` en la clase `Meta`.
- **Slugs:** Los modelos `Dependencia` y `Categoria` generan slugs automáticamente al guardar (`save`). Mantener este comportamiento.
- **Consultas:** Utilizar `select_related` o `prefetch_related` en las consultas para optimizar el acceso a la base de datos (especialmente para `Afiliado`, `Categoria` y `Dependencia`).

## Variables de Entorno
El proyecto utiliza variables de entorno para su configuración (ver `.env.local.example` y `.env.prod.example`):
- `SECRET_KEY`: Clave secreta de Django.
- `DEBUG`: Booleano para el modo depuración.
- `ALLOWED_HOSTS`: Lista de hosts permitidos.
- `POSTGRES_*`: Configuración de conexión a la base de datos PostgreSQL.

## Comandos Útiles
- **Desarrollo:** `python manos/manage.py runserver`
- **Migraciones:** `python manos/manage.py makemigrations` / `python manos/manage.py migrate`
- **Docker:** `docker-compose up --build`
