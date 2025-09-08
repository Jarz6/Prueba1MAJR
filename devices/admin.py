from django.contrib import admin
from .models import Device, Measurement, Alert

admin.site.register(Device)
admin.site.register(Measurement)
admin.site.register(Alert)
