from django.db import models

# Create your models here.
class Hospede(models.Model):
    nome = models.CharField(max_length=100)
    documento = models.CharField(max_length=20)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    data_checkin = models.DateField()
