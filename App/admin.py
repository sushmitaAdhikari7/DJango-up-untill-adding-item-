from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import StationeryItem, StationeryStock

admin.site.register(StationeryItem)
admin.site.register(StationeryStock)

