from django.urls import path

from . import views

app_name = 'catalogo'

urlpatterns = [
    # Rutas HTML existentes
    path('', views.prestacion_lista, name='lista'),
    path('prestacion/<slug:slug>/', views.prestacion_detalle, name='detalle'),
    path('gestion/', views.gestion_prestaciones, name='gestion'),
    path('gestion/nueva/', views.prestacion_crear, name='crear'),
    path('gestion/editar/<slug:slug>/', views.prestacion_editar, name='editar'),
    path('gestion/eliminar/<slug:slug>/', views.prestacion_eliminar, name='eliminar'),
    path('gestion/reactivar/<slug:slug>/', views.prestacion_reactivar, name='reactivar'),

    # Endpoints API RESTful (JSON)
    path('api/especialidades/', views.api_lista_especialidades, name='api_lista_especialidades'),
    path('api/especialidades/<int:pk>/', views.api_detalle_especialidad, name='api_detalle_especialidad'),
    path('api/prestaciones/', views.api_lista_prestaciones, name='api_lista_prestaciones'),
    path('api/prestaciones/<int:pk>/', views.api_detalle_prestacion, name='api_detalle_prestacion'),

    # Interfaz Front End que consume la API
    path('panel-api/', views.vista_consumo_api, name='panel_api'),
]