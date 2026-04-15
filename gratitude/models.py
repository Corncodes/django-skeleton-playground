from django.db import models

# Create your models here.


class DayModel(models.Model):
    date = models.DateField(unique=True)
    gratitude = models.TextField()

    def __str__(self):
        return f"{self.date}: {self.gratitude[:50]}..."


class MonthModel(models.Model):
    month = models.CharField(max_length=20, unique=True)
    season = models.CharField(max_length=20)
    question = models.ForeignKey(DayModel, on_delete=models.CASCADE)
    comment = models.TextField()

    def __str__(self):
        return f"{self.month} ({self.season}): {self.comment[:50]}..."
