# Dockerfile
FROM python:3.11-slim

# Variables de ambiente recomendadas
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Crear carpeta de la app
WORKDIR /app

# Instalar dependencias del sistema necesarias
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copiar archivos de requirements y luego instalar dependencias
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copiar el código de la app
COPY . /app

# Exponer el puerto donde Gunicorn escuchará (interno)
EXPOSE 8000

# crear directorio para archivos persistentes (DB, uploads)
VOLUME ["/app/instance"]

# Comando por defecto para arrancar gunicorn con Uvicorn (ASGI)
CMD ["gunicorn", "--chdir", ".", "-w", "4", "-b", "0.0.0.0:8000", "wsgi:app"]

