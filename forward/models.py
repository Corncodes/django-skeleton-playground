from django.db import models

# Create your models here.


class ForwardModel(models.Model):
    days = models.CharField(max_length=244)
    years = models.CharField(max_length=244)
    quote = models.CharField(max_length=244)

    def __str__(self):
        return f"{self.days} {self.years} {self.quote}"
