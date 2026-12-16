from django.test import TestCase

from .models import Asignatura, Docente, Horario, Sala


class ListaHorariosTests(TestCase):
    def setUp(self):
        self.docente = Docente.objects.create(
            rut='11.111.111-1',
            nombre='Ana Docente',
            email='ana@example.com',
            especialidad='Matemática',
        )
        self.otro_docente = Docente.objects.create(
            rut='22.222.222-2',
            nombre='Beatriz Docente',
            email='beatriz@example.com',
            especialidad='Historia',
        )
        self.sala = Sala.objects.create(
            codigo='S-101',
            capacidad=30,
            tipo='SALA',
        )
        self.asignatura_primero = Asignatura.objects.create(
            codigo_asignatura='MAT101',
            nombre='Matemática I',
            creditos=5,
            horas_semanales=4,
            semestre=1,
        )
        self.asignatura_segundo = Asignatura.objects.create(
            codigo_asignatura='HIS102',
            nombre='Historia II',
            creditos=4,
            horas_semanales=3,
            semestre=2,
        )
        Horario.objects.create(
            asignatura=self.asignatura_primero,
            docente=self.docente,
            sala=self.sala,
            jornada='DIURNA',
            dia='LUN',
            hora_inicio='08:00',
            hora_fin='09:00',
        )
        Horario.objects.create(
            asignatura=self.asignatura_segundo,
            docente=self.otro_docente,
            sala=self.sala,
            jornada='VESPERTINA',
            dia='MAR',
            hora_inicio='18:00',
            hora_fin='19:00',
        )

    def test_combines_semester_jornada_and_day_filters(self):
        response = self.client.get(
            '/horarios/',
            {'semestre': '2', 'jornada': 'VESPERTINA', 'dia': 'MAR'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['horarios']), list(
            Horario.objects.filter(
                asignatura__semestre=2,
                jornada='VESPERTINA',
                dia='MAR',
            )
        ))
        self.assertContains(response, 'Historia II')
        self.assertNotContains(response, 'Matemática I')

    def test_invalid_day_filter_does_not_break_schedule_page(self):
        response = self.client.get('/horarios/', {'dia': 'no-es-un-dia'})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['horarios']), 2)

    def test_filter_form_lists_days_and_keeps_selected_values(self):
        response = self.client.get(
            '/horarios/',
            {'semestre': '1', 'jornada': 'DIURNA', 'dia': 'LUN'},
        )

        self.assertContains(response, 'name="semestre"')
        self.assertContains(response, 'name="jornada"')
        self.assertContains(response, 'name="dia"')
        self.assertContains(response, 'src="/static/gestion/img/logo.svg"')
        self.assertContains(response, 'value="1" selected')
        self.assertContains(response, 'value="DIURNA" selected')
        self.assertContains(response, 'value="LUN" selected')
        self.assertContains(response, 'Ana Docente')
