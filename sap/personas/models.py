from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.utils import timezone

from django.db import models


# Create your models here.
class Telefono(models.Model):
    numero = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message="El número debe tener exactamente 10 dígitos numéricos."
            )
        ],
        unique=True  # opcional, si no quieres números repetidos
    )
    tipo_CHOICES =[
        ('C','Casa o domicilio'),
        ('p','personal '),
        ('t','trabajo')
    ]
    tipo = models.CharField(
        max_length=1,
        choices=tipo_CHOICES,
    )

    def __str__(self):
        return f'{self.numero}'


class Domicilio(models.Model):
    calle = models.CharField(max_length=100)
    no_calle = models.IntegerField()
    pais = models.CharField(max_length=100)


    def __str__(self):
        return f'Domicilio {self. calle} {self.no_calle} {self.pais}'



class Persona(models.Model):  # lo unico que cambia es el nombre de la clase modelo
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    email = models.CharField(max_length=30)
    edad = models.IntegerField()
    fecha_registro = models.DateField(auto_now_add=True)


    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'UNA MARIPOSAAAAAA')
    ]

    sexo = models.CharField(
        max_length=1,
        choices=SEXO_CHOICES,
    )

    ESTADO_CHOICES = [
        ("A", "Activo"),
        ("I", "Inactivo"),
    ]
    ESTADO = models.CharField(max_length=1, choices=ESTADO_CHOICES, default="A")

    direccion = models.ForeignKey(Domicilio, on_delete=models.SET_NULL, null=True)
    #direccion = models.ForeignKey(Domicilio, on_delete=models.CASCADE, null=True)  elimina toda la fila de la dependiete cuando borras de la independiente
    telefono = models.ForeignKey(Telefono, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f'Persona  {self.nombre} {self.apellido}'

