
from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    dpi = models.CharField(max_length=20)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    direccion = models.TextField()

    def __str__(self):
        return self.nombre

class Publicacion(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Estudiante, on_delete=models.PROTECT, related_name='publicaciones_autor')
    autorizador = models.ForeignKey(Estudiante, on_delete=models.PROTECT, related_name='publicaciones_autorizadas')
    fecha = models.DateField()

    def __str__(self):
        return self.titulo
