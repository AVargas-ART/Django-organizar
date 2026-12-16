from django.shortcuts import render

# Create your views here.
from .models import Horario


def lista_horarios(request):
    semestre_filtro = request.GET.get('semestre', '')
    jornada_filtro = request.GET.get('jornada', '')
    dia_filtro = request.GET.get('dia', '')
    horarios = Horario.objects.select_related('asignatura', 'docente', 'sala')

    if semestre_filtro in ('1', '2'):
        horarios = horarios.filter(asignatura__semestre=semestre_filtro)
    else:
        semestre_filtro = ''

    if jornada_filtro in ('DIURNA', 'VESPERTINA'):
        horarios = horarios.filter(jornada=jornada_filtro)

    if dia_filtro in dict(Horario.DIAS):
        horarios = horarios.filter(dia=dia_filtro)
    else:
        dia_filtro = ''

    return render(request, 'gestion/horarios.html',
                  {
                      'horarios': horarios,
                      'semestre_activo': semestre_filtro,
                      'jornada_activa': jornada_filtro,
                      'dia_activo': dia_filtro,
                      'dias': Horario.DIAS,
                  })