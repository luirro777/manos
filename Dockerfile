FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instalamos dependencias de sistema necesarias para compilar psycopg2 y otras libs
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

# Instalamos dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el código de la aplicación
COPY manos/ .

# Seguridad: Creamos un usuario no-root y le damos permisos sobre el directorio /app
RUN adduser --disabled-password --gecos "" django_user && \
    chown -R django_user:django_user /app

# Cambiamos al usuario no privilegiado
USER django_user

EXPOSE 8000

# Fallback predeterminado (aunque se sobreescriba en el compose)
CMD ["gunicorn", "manos.wsgi:application", "--bind", "0.0.0.0:8000"]



