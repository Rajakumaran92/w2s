from django.contrib import admin
from .models import DynamicForm, DynamicData

@admin.register(DynamicForm)
class DynamicFormAdmin(admin.ModelAdmin):
    list_display = ('field_name', 'field_type', 'is_required', 'created_at')
    list_filter = ('field_type', 'is_required')
    search_fields = ('field_name',)

@admin.register(DynamicData)
class DynamicDataAdmin(admin.ModelAdmin):
    list_display = ('field_name', 'field_value', 'created_at')
    search_fields = ('field_name', 'field_value')
