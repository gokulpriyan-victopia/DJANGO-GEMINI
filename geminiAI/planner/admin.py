from django.contrib import admin
from .models import PlannerEntry

@admin.register(PlannerEntry)
class PlannerEntryAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'updated_at']
    search_fields = ['title', 'description']
