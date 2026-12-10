from django.contrib import admin
from cars.models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "brand",
        "model",
        "year",
        "color",
        "price",
        "mileage"
    )

    search_fields = ("brand", "model")
    list_filter = ("brand", "year", "color")