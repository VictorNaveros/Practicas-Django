from django.contrib import admin
from django.urls import path
from . import views

app_name= "persona.app"

urlpatterns = [
    path('listar-todos/', views.ListAllEmpleados.as_view()),
    path('listar-area/<shorname>/', views.ListByAreaEmpleado.as_view()),
    path('listar-clave/', views.ListEmpleadosByKword.as_view()),
    path('listar-trabajo/<job>/', views.ListByJobEmpleado.as_view()),
    path('listar-habilidades/', views.ListHabilidadesEmpleado.as_view()),
    path('detalle-empleado/<pk>/', views.EmpleadoDetailView.as_view()),
    path('crear-empleado/', views.EmpleadoCreateView.as_view()),
    path(
        'success/',
        views.SuccessView.as_view(),
        name='correcto'
        ),
    path(
        'seactualizo/',
        views.SeactualizoView.as_view(),
        name='seactualizo'
        ),
    path('editar-empleado/<pk>/', views.EmpleadoUpdateView.as_view() ),
    path('eliminar-empleado/<pk>/', views.EmpleadoDeleteView.as_view()),
]

#Protocolo http https, peticiones get, post, put, delete