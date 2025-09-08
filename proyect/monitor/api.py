from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Equipo, Lectura
from .serializers import EquipoSerializer, LecturaSerializer

class EquipoViewSet(viewsets.ModelViewSet):
    queryset = Equipo.objects.all().order_by("ciudad", "direccion", "modelo")
    serializer_class = EquipoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["numero_serie", "modelo", "direccion", "ciudad"]
    ordering_fields = ["modelo", "ciudad", "numero_serie"]

    @action(detail=True, methods=["get"])
    def ultima_lectura(self, request, pk=None):
        equipo = self.get_object()
        ultima = equipo.lecturas.first()  # gracias a Meta.ordering = ['-timestamp']
        if not ultima:
            return Response(None)
        return Response(LecturaSerializer(ultima).data)

class LecturaViewSet(viewsets.ModelViewSet):
    queryset = Lectura.objects.select_related("equipo").all()
    serializer_class = LecturaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["equipo__numero_serie", "equipo__modelo", "equipo__ciudad"]
    ordering_fields = ["timestamp", "temperatura_trabajo", "corriente_trabajo"]
    ordering = ["-timestamp"]

    def get_queryset(self):
        qs = super().get_queryset()
        equipo_id = self.request.query_params.get("equipo_id")
        if equipo_id:
            qs = qs.filter(equipo_id=equipo_id)
        return qs
