from django.db import models

# Create your models here.


class Conto(models.Model):
    codice = models.CharField(max_length=10, unique=True)
    nome = models.CharField(max_length=100)
    categoria = models.CharField(
        max_length=50,
        choices=[
            ("ATTIVO", "Attivo"),
            ("PASSIVO", "Passivo"),
            ("COSTO", "Costo"),
            ("RICAVO", "Ricavo"),
            ("PATRIMONIO_NETTO", "Patrimonio netto"),
        ],
    )

    class Meta:
        verbose_name_plural = "Conti"

    def __str__(self):
        return f"{self.codice} - {self.nome}"


class ScritturaContabile(models.Model):
    data = models.DateField()
    descrizione = models.CharField(max_length=200)

    class Meta:
        verbose_name_plural = "Scritture"

    def __str__(self):
        return f"{self.data} - {self.descrizione}"


class RigaScrittura(models.Model):
    scrittura = models.ForeignKey(
        ScritturaContabile, on_delete=models.CASCADE, related_name="righe"
    )
    conto = models.ForeignKey(Conto, on_delete=models.PROTECT)
    dare = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    avere = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        verbose_name_plural = "Scritture Contabili"

    def __str__(self):
        return f"{self.conto.nome} D:{self.dare} A:{self.avere}"
