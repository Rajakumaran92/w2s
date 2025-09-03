from django import forms
from .models import DynamicForm, DynamicData

class DynamicFormBuilder:
    @staticmethod
    def create_form():
        form_fields = {}
        dynamic_fields = DynamicForm.objects.all()
        
        for field in dynamic_fields:
            if field.field_type == 'text':
                form_fields[field.field_name] = forms.CharField(required=field.is_required)
            elif field.field_type == 'number':
                form_fields[field.field_name] = forms.IntegerField(required=field.is_required)
            elif field.field_type == 'email':
                form_fields[field.field_name] = forms.EmailField(required=field.is_required)
            
        return type('DynamicForm', (forms.Form,), form_fields)