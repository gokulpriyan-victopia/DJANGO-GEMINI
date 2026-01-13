from django.contrib import admin
from .models import PlannerEntry, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1

@admin.register(PlannerEntry)
class PlannerEntryAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'updated_at']
    search_fields = ['title', 'description']
    inlines = [TaskInline]

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['name', 'planner_entry', 'is_completed']
    list_filter = ['is_completed']
    search_fields = ['name']
