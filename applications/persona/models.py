from django.db import models
from applications.departamento.models import *
from ckeditor.fields import RichTextField

class Habilidades(models.Model):
    habilidad= models.CharField('Habilidad', max_length=50)

    class Meta:
        verbose_name = 'Habilidad'
        verbose_name_plural = 'Habilidades Empleados'

    def __str__(self):
        return str(self.id) + '-' + self.habilidad

# Create your models here.
class Empleados(models.Model):
    #Modelo para una tabla de Empleados
    JOB_CHOICES=(
        ("0", "Contador"),
        ("1", "Administrador"),
        ("2", "Economista"),
        ("3", "Profesor"),
        ("4", "Instructor"),
        ("5", "Soldado Profesional"),
    )
    GENERO=(
        ('M','Masculino'),
        ('F', 'Femenino'),
        ('N', 'Prefiero no Decirlo'),
        ('O', 'Otro')
    )

    firts_name= models.CharField('Nombre', max_length=60)
    last_name= models.CharField('Apellido', max_length=60)
    full_name= models.CharField('Nombre Completo', max_length=120, blank=True)

    genero= models.CharField('Genero', max_length=1, choices=GENERO, default='N')
    job= models.CharField('Trabajo', max_length=3, choices=JOB_CHOICES)
    departamento= models.ForeignKey(Departamento, on_delete=models.CASCADE)

    habilidades= models.ManyToManyField(Habilidades)
    hoja_vida = RichTextField()
    foto = models.ImageField(upload_to='empleados_fotos/', null=True, blank=True)
    certificados=models.FileField(upload_to='certificados/',max_length=255, null= True, blank=True, verbose_name='Certificados PDF')

    class Meta:
        verbose_name = 'Mi Empleado'
        verbose_name_plural = 'Empleados de la Empresa'
        ordering = ['firts_name','last_name']
        unique_together = ('firts_name', 'departamento')
    
    def __str__(self):
        return str(self.id) + '-'+ self.firts_name + '-' + self.last_name
