# from django.shortcuts import render

# Create your views here. 

from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Equipo, Lectura

# --- Vistas simples (inicio y detalle) ---
def lista_equipos(request):
    equipos = Equipo.objects.all()
    # Debug para verificar en consola que las direcciones llegan bien
    for e in equipos:
        print("DEBUG direccion:", e.direccion)
    return render(request, "monitor/lista_equipos.html", {"equipos": equipos})


def detalle_equipo(request, equipo_id):
    equipo = get_object_or_404(Equipo, id=equipo_id)
    lecturas = equipo.lecturas.all()  # usa el nombre por defecto
    return render(request, "monitor/detalle_equipo.html", {
        "equipo": equipo,
        "lecturas": lecturas,
    })



# --- CRUD de Equipo ---
class EquipoListView(ListView):
    model = Equipo
    template_name = 'monitor/equipo_list.html'     # crea si vas a usarla
    context_object_name = 'equipos'
    ordering = ['id']

class EquipoCreateView(CreateView):
    model = Equipo
    fields = ['numero_serie', 'modelo', 'direccion', 'ciudad']
    template_name = 'monitor/equipo_form.html'     # crea si vas a usarla
    success_url = reverse_lazy('equipo_list')

class EquipoUpdateView(UpdateView):
    model = Equipo
    fields = ['numero_serie', 'modelo', 'direccion', 'ciudad']
    template_name = 'monitor/equipo_form.html'
    success_url = reverse_lazy('equipo_list')

class EquipoDeleteView(DeleteView):
    model = Equipo
    template_name = 'monitor/equipo_confirm_delete.html'  # crea si vas a usarla
    success_url = reverse_lazy('equipo_list')

# --- Listado y creación de Lecturas ---
class LecturaListView(ListView):
    model = Lectura
    template_name = 'monitor/lectura_list.html'   # crea si vas a usarla
    context_object_name = 'lecturas'

    def get_queryset(self):
        equipo_id = self.kwargs['equipo_id']
        return Lectura.objects.filter(equipo_id=equipo_id).order_by('-timestamp')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['equipo'] = get_object_or_404(Equipo, pk=self.kwargs['equipo_id'])
        return ctx

class LecturaCreateView(CreateView):
    model = Lectura
    fields = ['temperatura_entrada', 'temperatura_trabajo', 'corriente_trabajo']
    template_name = 'monitor/lectura_form.html'   # crea si vas a usarla

    def form_valid(self, form):
        equipo = get_object_or_404(Equipo, pk=self.kwargs['equipo_id'])
        form.instance.equipo = equipo
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('detalle_equipo', kwargs={'equipo_id': self.kwargs['equipo_id']})
