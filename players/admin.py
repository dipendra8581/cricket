from django.contrib import admin

from .models import Player


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "price", "phone")
    list_filter = ("role",)
    search_fields = ("name", "phone")

