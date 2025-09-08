""" from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_equipos, name="lista_equipos"),
    path('equipo/<int:equipo_id>/', views.detalle_equipo, name="detalle_equipo"),
]
"""

"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_equipos, name="lista_equipos"),
    path('equipo/<int:equipo_id>/', views.detalle_equipo, name="detalle_equipo"),
    path('api/equipo/<int:equipo_id>/latest/', views.api_ultima_lectura, name="api_ultima_lectura"),  # 👈 nuevo
    # nuevas del CRUD de Equipo
    path('equipos/', views.equipo_list, name="equipo_list"),
    path('equipos/nuevo/', views.equipo_create, name="equipo_create"),
    
    
    # CRUD Equipos
    path('equipos/', views.equipo_list, name="equipo_list"),
    path('equipos/nuevo/', views.equipo_create, name="equipo_create"),
    path('equipos/<int:pk>/editar/', views.equipo_update, name="equipo_update"),
    path('equipos/<int:pk>/eliminar/', views.equipo_delete, name="equipo_delete"),

    # Lecturas por equipo
    path('equipo/<int:equipo_id>/lecturas/', views.lectura_list, name="lectura_list"),
    path('equipo/<int:equipo_id>/lecturas/nueva/', views.lectura_create, name="lectura_create"),

     
    
    ]

de aqui al 5 de se

from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_equipos, name='lista_equipos'),
    path('equipo/<int:equipo_id>/', views.detalle_equipo, name='detalle_equipo'),

    # CRUD si los tienes
    path('equipos/', views.EquipoListView.as_view(), name='equipo_list'),
    path('equipos/nuevo/', views.EquipoCreateView.as_view(), name='equipo_create'),
    path('equipos/<int:pk>/editar/', views.EquipoUpdateView.as_view(), name='equipo_update'),
    path('equipos/<int:pk>/eliminar/', views.EquipoDeleteView.as_view(), name='equipo_delete'),

    path('equipo/<int:equipo_id>/lecturas/', views.LecturaListView.as_view(), name='lectura_list'),
    path('equipo/<int:equipo_id>/lecturas/nueva/', views.LecturaCreateView.as_view(), name='lectura_create'),
]
"""

# proyect/monitor/urls.py
from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .api import EquipoViewSet, LecturaViewSet

router = DefaultRouter()
router.register(r'api/equipos', EquipoViewSet, basename='equipo')
router.register(r'api/lecturas', LecturaViewSet, basename='lectura')

#  Alias para mantener el nombre antiguo usado en la plantilla
equipo_latest = EquipoViewSet.as_view({'get': 'ultima_lectura'})

urlpatterns = [
    # Vistas HTML
    path('', views.lista_equipos, name='lista_equipos'),
    path('equipo/<int:equipo_id>/', views.detalle_equipo, name='detalle_equipo'),

    # API (alias con el nombre exacto que usa tu template)
    path('api/equipo/<int:pk>/latest/', equipo_latest, name='api_ultima_lectura'),

    # Rutas generadas por el router de DRF
    path('', include(router.urls)),
    
    path('equipos/', views.lista_equipos, name='equipos_html'),  # alias para la lista
    
    


]


