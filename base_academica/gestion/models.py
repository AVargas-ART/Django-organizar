from django.db import models

# Create your models here.
class Docente(models.Model):
    rut = models.CharField(max_length=12, unique=True, verbose_name="RUT Docente")
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


class Sala(models.Model):
    TIPO = [('SALA', 'Sala Clases'), ('LAB', 'Laboratorio Computación')]
    codigo = models.CharField(max_length=20, unique=True)
    capacidad = models.IntegerField()
    tipo = models.CharField(max_length=10, choices=TIPO, default='SALA')

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.codigo}"

class Asignatura(models.Model):
    SEMESTRE = [(1, 'Primer semestre'), (2, 'Segundo semestre'),(3, 'Tercer semestre'), (4, 'Cuarto semestre'), (5, 'Quinto semestre')]
    ESTADO = [('SIN_CURSAR', 'Sin cursar'),
              ('CURSANDO', 'Cursando'),
              ('APROBADA', 'Aprobada')]
    codigo_asignatura = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=100)
    creditos = models.IntegerField()
    horas_semanales = models.IntegerField()
    semestre = models.PositiveSmallIntegerField(choices=SEMESTRE, default=1)
    estado = models.CharField(max_length=20, choices=ESTADO, default='SIN_CURSAR')

    def __str__(self):
        return f"[{self.codigo_asignatura}] {self.nombre}"

class Horario(models.Model):
    JORNADA = [('DIURNA', 'Diurna'), ('VESPERTINA', 'Vespertina')]
    DIAS = [('LUN', 'Lunes'), ('MAR', 'Martes'), ('MIE', 'Miércoles'),
            ('JUE', 'Jueves'), ('VIE', 'Viernes'), ('SAB', 'Sábado')]

    asignatura = models.ForeignKey(Asignatura, on_delete=models.CASCADE)
    docente = models.ForeignKey(Docente, on_delete=models.RESTRICT)
    sala = models.ForeignKey(Sala, on_delete=models.RESTRICT)
    jornada = models.CharField(max_length=15, choices=JORNADA, default='DIURNA')
    dia = models.CharField(max_length=3, choices=DIAS)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()

    def __str__(self):
        return f"{self.asignatura.nombre} - {self.dia} {self.hora_inicio:%H:%M}"

