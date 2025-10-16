from django.shortcuts import render
from django.views.generic import TemplateView, ListView
from .models import Prueba

# Create your views here.
class IndexView(TemplateView):
    template_name = 'home/home.html'
    
class PruebaListaView(ListView):
    template_name = 'home/lista.html'
    queryset =['A','E','I','O','U']
    context_object_name = 'lista_prueba'


class PruebaModelListView(ListView):
    model = Prueba
    template_name = "home/prueba_model.html"
    context_object_name = "prueba_model" 

class ListaPrueba(ListView):
    template_name = "home/lista_prueba.html"
    model = Prueba
    context_object_name = "lista"
