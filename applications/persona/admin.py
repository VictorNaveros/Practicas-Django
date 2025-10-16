from django.contrib import admin
from .models import Empleados, Habilidades

# Register your models here.

admin.site.register(Habilidades)

class EmpleadoAdmin(admin.ModelAdmin):
    list_display=(
        'id',
        'firts_name',
        'last_name',
        'departamento',
        'job'
    )
    search_fields = ('firts_name',)
    list_filter = ('departamento', 'job', 'habilidades' )
    filter_horizontal = ('habilidades',)

admin.site.register(Empleados, EmpleadoAdmin)