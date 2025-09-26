from django.db import models

class Nominatim(models.Model):
    address = models.CharField(max_length=255)
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Nominatim'
        verbose_name_plural = 'Nominatims'

    def __str__(self):
        return f'{self.address} - ({self.latitude}, {self.longitude})'