## Evaluacion 4 Centro de Medico y Salud Back End + API + Front End

# RedSalud Vital — Sistema de Gestión Médica y API RESTful

Aplicación web desarrollada en **Django** y **Django REST Framework (DRF)** 

## Integrantes del Equipo
* **Diego Monteleone**
* **Ariel Venegas**
* **Andre Martínez**

## Stack Tecnológico
* **Lenguaje:** Python 3.13
* **Framework Back End:** Django
* **API REST & Autenticación:** Django REST Framework (`djangorestframework`), Simple JWT (`djangorestframework-simplejwt`)
* **Front End:** HTML5, Bootstrap 5, JavaScript (API `fetch`)
* **Base de Datos:** SQLite3 (entorno de desarrollo)

## Arquitectura y Rutas Principales

| Módulo / Recurso | Ruta | Métodos HTTP | Descripción |

**Panel de Administración** | `/admin/` | `GET`, `POST` | Panel personalizado en español (*RedSalud Vital - Panel de Control*). |
**Obtener Token JWT** | `/api/token/` | `POST` | Genera el par de tokens `access` y `refresh` mediante credenciales. |
**Refrescar Token JWT** | `/api/token/refresh/` | `POST` | Renueva el token `access` enviando un `refresh` token válido. |
**API Especialidades (Lista)** | `/catalogo/api/especialidades/` | `GET`, `POST` | Lista todas las especialidades médicas o crea una nueva en JSON. |
**API Especialidades (Detalle)** | `/catalogo/api/especialidades/<id>/` | `GET`, `PUT`, `PATCH`, `DELETE` | Consulta, actualiza o elimina una especialidad específica. |
**API Prestaciones (Lista)** | `/catalogo/api/prestaciones/` | `GET`, `POST` | Lista todas las prestaciones médicas o registra una nueva en JSON. |
**API Prestaciones (Detalle)** | `/catalogo/api/prestaciones/<id>/` | `GET`, `PUT`, `PATCH`, `DELETE` | Consulta, actualiza parcial/totalmente o elimina una prestación. |
**Panel Front End API** | `/catalogo/panel-api/` | `GET` | Interfaz web que consume los endpoints CRUD vía `fetch` (JSON). |

## Control de Usuarios y Permisos
* **Administrador (`admin`):** Superusuario con acceso total al panel de control y gestión de modelos.
* **Grupo `Paciente 2`:** Rol restringido con permisos exclusivos de lectura (`Can view especialidad médica` y `Can view prestación médica`).
* **Usuario `DiegoM`:** Cuenta estándar sin privilegios de superusuario asignada al grupo `Paciente 2`.

## Instalación y Ejecución Local

1. **Clonar el repositorio e ingresar al directorio:**
   ```bash
   git clone https://github.com/Dakrxg/centro-de-medico-salud.git

   python -m venv .venv
# En Windows (PowerShell):
.venv\Scripts\Activate.ps1

# pip install -r requirements.txt

# python manage.py migrate
# python manage.py runserver

Enviar petición POST a http://127.0.0.1:8000/api/token/

{
  "username": "DiegoM",
  "password": "Chile2004@"
}