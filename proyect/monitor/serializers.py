from rest_framework import serializers
from .models import Equipo, Lectura

class EquipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipo
        fields = ["id", "numero_serie", "modelo", "direccion", "ciudad"]

class LecturaSerializer(serializers.ModelSerializer):
    equipo_id = serializers.PrimaryKeyRelatedField(
        source="equipo", queryset=Equipo.objects.all(), write_only=True
    )
    equipo = EquipoSerializer(read_only=True)

    class Meta:
        model = Lectura
        fields = [
            "id", "equipo", "equipo_id",
            "temperatura_entrada", "temperatura_trabajo", "corriente_trabajo",
            "timestamp",
        ]
        read_only_fields = ["id", "equipo", "timestamp"]
