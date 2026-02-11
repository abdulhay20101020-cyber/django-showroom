from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=100, verbose_name="Brend nomi")
    country = models.CharField(max_length=100, verbose_name="Davlat")

    def __str__(self):
        return self.name


class Car(models.Model):
    brand = models.ForeignKey(
        Brand, on_delete=models.CASCADE, verbose_name="Brend", null=True, blank=True
    )
    model_name = models.CharField(max_length=100, verbose_name="Model nomi")
    year = models.IntegerField(verbose_name="Ishlab chiqarilgan yil")
    color = models.CharField(max_length=50, verbose_name="Rangi", default="White")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narxi")
    engine = models.CharField(max_length=50, verbose_name="Dvigatel")
    ot_kuchi = models.IntegerField(verbose_name="Ot kuchi")
    fuel_type = models.CharField(max_length=50, verbose_name="Yoqilg‘i turi")
    transmission = models.CharField(max_length=50, verbose_name="Uzatish qutisi")
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    def __str__(self):
        return f"{self.brand.name if self.brand else ''} {self.model_name}"
