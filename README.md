# Entrega 2 - Proyecto Telemática

**Autor:** Juan Manuel Lopera Soto  
**Curso:** Telemática  
**Entrega:** 2  

Este proyecto corresponde a la **Entrega 2 de la asignatura de Telemática**, donde se desarrolla una **aplicación web sencilla** desplegada con contenedores Docker y preparada para correr en la nube (EC2 de AWS) con un dominio configurado.  

El proyecto incluye:

- Un **sitio informativo** (index, about).  
- Un **sitio CRUD de usuarios** (listar, crear, editar, eliminar).  
- Configuración con **Flask + SQLAlchemy + Gunicorn**.  
- **NGINX** como reverse proxy.  
- Contenedores Docker listos para levantar todo el stack.  

---

## 📂 Estructura del proyecto

```
Taller2/
│
├── app.py                 # Archivo principal Flask
├── wsgi.py                # Entrada para Gunicorn
├── models.py              # Modelos SQLAlchemy
├── config.py              # Configuración de Flask/SQLAlchemy
├── requirements.txt       # Dependencias Python
├── Dockerfile             # Imagen Docker para la app Flask
├── docker-compose.yml     # Compose para app + NGINX
├── nginx/
│   └── conf.d/
│       └── mysite.conf    # Configuración NGINX
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── users_list.html
│   └── user_form.html
└── .gitignore
```

---

## ⚙️ Requisitos

- Docker >= 20.x  
- Docker Compose >= 2.x  
- Python >= 3.11 (solo si quieres correr local sin Docker)  

---

## 🏗️ Setup con Docker (local)

1. Clonar el repositorio:

```bash
git clone https://github.com/JLopera10/Entrega2Telematica
cd Entrega2Telematica
```

2. Construir y levantar los contenedores:

```bash
docker compose build --no-cache
docker compose up -d
```

3. Verificar logs:

```bash
docker compose logs -f
```

4. Acceder desde el navegador:

```
http://localhost      # Sitio informativo
http://localhost/users # Sitio CRUD de usuarios
```

> NGINX ya actúa como reverse proxy hacia la app Flask en el contenedor.

---

## 🐳 Docker Compose

El `docker-compose.yml` levanta dos contenedores:

- `entrega2_app` → Flask + Gunicorn  
- `entrega2_nginx` → NGINX, sirve como reverse proxy  

NGINX apunta al contenedor de Flask usando:

```nginx
upstream entrega2_app {
    server entrega2_app:8000;
}
```

---

## 🔧 Configuración de Flask

- `app.py` usa **Flask Factory Pattern** (`create_app()`).  
- `wsgi.py` expone `app` para Gunicorn:

```python
from app import create_app
app = create_app()
```

- Base de datos SQLite local (`instance/`)  
- CRUD de usuarios con SQLAlchemy  

---

## 🌐 Deploy en EC2 + dominio

1. Crear una instancia EC2 (Ubuntu 22.04 recomendada).  
2. Abrir puertos 80 (HTTP) y 443 (HTTPS si hay SSL) en el Security Group.  
3. Subir archivos del proyecto a EC2.  
4. Instalar Docker y Docker Compose en EC2.  
5. Ejecutar:

```bash
docker compose build
docker compose up -d
```

6. Apuntar tu dominio a la IP pública de EC2.  
7. Acceder a:

```
http://taller2telematica.3utilities.com      # Sitio informativo
http://taller2telematica.3utilities.com/users # CRUD usuarios
```

(taller2.telematica.3utilities fue mi dominio usado, pero es necesario reemplazarlo por un dominio que apunte a la IP publica del EC2)

---

## 🖌️ Templates HTML

- `base.html` → layout principal, navbar y mensajes flash.  
- `index.html` → página principal con bienvenida y descripción de la entrega.  
- `about.html` → información del proyecto y objetivos.  
- `users_list.html` → lista de usuarios con opciones CRUD.  
- `user_form.html` → formulario para crear/editar usuarios.  

Todos los templates usan **Bootstrap 5** para diseño responsivo.

---
