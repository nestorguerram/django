

# Register your models here.
from django.contrib import admin
from .models import Equipo, Lectura

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('numero_serie', 'modelo', 'ciudad', 'direccion')
    search_fields = ('numero_serie', 'modelo', 'ciudad', 'direccion')

@admin.register(Lectura)
class LecturaAdmin(admin.ModelAdmin):
    list_display = ('equipo', 'temperatura_entrada', 'temperatura_trabajo', 'corriente_trabajo', 'timestamp')
    list_filter = ('equipo', 'timestamp')

