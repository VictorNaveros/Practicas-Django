from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib import messages
#Importacion de Vistas Genericas
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    TemplateView,
    UpdateView,
    DeleteView,
)

#Importacion de Modelos
from . models import *


# Create your views here.
class ListAllEmpleados(ListView):
    template_name = 'persona/list_all.html'
    paginate_by = 6
    ordering= 'firts_name'
    model = Empleados

class ListByAreaEmpleado(ListView):
    template_name = 'persona/list_area.html'
    model = Empleados

    def get_queryset(self):
        area= self.kwargs['shorname']
        lista= Empleados.objects.filter(
            departamento__shor_name= area
        )
        return lista 
    
class ListEmpleadosByKword(ListView):
    '''Listar Empleados por palabra clave'''
    template_name = 'persona/list_clave.html'
    context_object_name='empleados'

    def get_queryset(self):
        print('**********')
        palabra_clave= self.request.GET.get("kword", '')
        lista= Empleados.objects.filter(
            firts_name__icontains= palabra_clave
        )  
        return lista

class ListByJobEmpleado(ListView):
    template_name = 'persona/list_job.html'
    model = Empleados
    context_object_name = 'empleados'   # opcional, para usar {{ empleados }} en el template

    def get_queryset(self):
        trabajo = self.kwargs['job']
        lista = Empleados.objects.filter(
            job=trabajo
        )
        return lista

class ListHabilidadesEmpleado(ListView):
    template_name= 'persona/habiliades.html'
    model= Habilidades
    context_object_name='habilidades'

    def get_queryset(self):
        empleado= Habilidades.objects.all()
        #print(empleado.habilidades.all())
        return empleado
    
class EmpleadoDetailView(DetailView):
    model= Empleados
    template_name='persona/detail_empleado.html'

    def get_context_data(self, **kwargs):
        context= super(EmpleadoDetailView, self).get_context_data(**kwargs)
        context['Titulo']= 'Empleado del mes'
        context['empleado'] = context['object']
        return context

class SuccessView(TemplateView):
    template_name='persona/success.html'

class SeactualizoView(TemplateView):
    template_name='persona/seactualizo.html'

class EmpleadoCreateView(CreateView):
    template_name='persona/add.html'
    model= Empleados
    fields= ['firts_name', 'last_name','job', 'departamento', 'habilidades',]

    def form_valid(self, form):
        #Logrica del Proceso de Validacion
        empleado= form.save()
        empleado.full_name= empleado.firts_name + ' ' + empleado.last_name
        empleado.save()
        messages.success(self.request, f"✅ El empleado {empleado.full_name} fue creado correctamente.")
        
        # Volver a renderizar el mismo formulario vacío (para crear otro si se desea)
        form = self.get_form_class()()
        return render(self.request, self.template_name, {'form': form})
    
class EmpleadoUpdateView(UpdateView):
    template_name='persona/update.html'
    model= Empleados
    fields= ['firts_name', 'last_name','job', 'departamento', 'habilidades',]

    def post(self,request, *args,**kwargs):
        self.object= self.get_object()
        print('**********Metodo Post**********')
        print('*******************************')
        #print(request.POST)
        print(request.POST['firts_name'])
        return super().post(request, *args,**kwargs)
    
    def form_valid(self, form):
        #Logrica del Proceso de Validacion
        print('**********Metodo Form Valid**********')
        print('*******************************')
        form.save()
        # Agregar mensaje de éxito (sin redirección)
        messages.success(self.request, f"✅ El empleado {form.instance.firts_name} {form.instance.last_name} fue actualizado correctamente.")
        return render(self.request, self.template_name, {'form': form, 'object': form.instance})
    

class EmpleadoDeleteView(DeleteView):
    model= Empleados
    template_name= 'persona/delete.html'
    
    def post(self, request, *args, **kwargs):
        empleado = self.get_object()
        nombre = f"{empleado.firts_name} {empleado.last_name}"
        empleado.delete()
        # Agrega el mensaje sin redirigir
        messages.success(request, f"✅ El empleado {nombre} fue eliminado correctamente.")

        # Renderiza de nuevo la misma plantilla mostrando el mensaje
        return render(request, self.template_name)