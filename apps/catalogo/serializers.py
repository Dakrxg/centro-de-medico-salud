from rest_framework import serializers
from .models import EspecialidadMedica, PrestacionMedica


class EspecialidadMedicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EspecialidadMedica
        fields = [
            'id',
            'nombre',
            'slug',
            'descripcion',
            'icono',
            'activa',
            'creada_en',
        ]
        read_only_fields = ['id', 'slug', 'creada_en']


class PrestacionMedicaSerializer(serializers.ModelSerializer):
    especialidad_nombre = serializers.CharField(
        source='especialidad.nombre',
        read_only=True
    )

    class Meta:
        model = PrestacionMedica
        fields = [
            'id',
            'especialidad',
            'especialidad_nombre',
            'codigo',
            'slug',
            'nombre',
            'descripcion',
            'requisitos',
            'arancel',
            'duracion_minutos',
            'cupos_diarios',
            'estado',
            'imagen',
            'destacada',
            'vigente',
            'fecha_creacion',
            'fecha_actualizacion',
        ]
        read_only_fields = [
            'id',
            'slug',
            'fecha_creacion',
            'fecha_actualizacion',
        ]