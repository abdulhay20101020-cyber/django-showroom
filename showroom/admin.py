from django.contrib import admin
from .models import Brand, Car

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model_name', 'brand', 'year', 'price', 'ot_kuchi', 'fuel_type')
    search_fields = ('model_name', 'brand__name')
    list_filter = ('brand', 'year', 'fuel_type')
