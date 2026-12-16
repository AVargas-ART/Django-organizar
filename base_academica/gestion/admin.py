from django.contrib import admin

# Register your models here.
from .models import Docente, Sala, Asignatura, Horario


@admin.register(Docente)
class DocenteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'rut', 'email', 'especialidad')
    search_fields = ('nombre', 'rut')


@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'tipo', 'capacidad')
    list_filter = ('tipo',)


@admin.register(Asignatura)
class AsignaturaAdmin(admin.ModelAdmin):
    list_display = ('codigo_asignatura', 'nombre', 'creditos', 'horas_semanales')


@admin.register(Horario)
class HorarioAdmin(admin.ModelAdmin):
    list_display = ('asignatura', 'docente', 'sala', 'jornada', 'dia', 'hora_inicio', 'hora_fin')
    list_filter = ('jornada', 'dia')