from django.contrib import admin
from .models import DayModel
from .models import MonthModel

# Register your models here.
admin.site.register(DayModel)
admin.site.register(MonthModel)
