from django.contrib import admin
from .models import Shot


@admin.register(Shot)
class ShotAdmin(admin.ModelAdmin):
    list_display = ("title", "designer", "category", "likes")
    search_fields = ("title", "designer", "category")
    list_filter = ("category",)