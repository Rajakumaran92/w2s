from rest_framework import serializers
from .models import DynamicForm, DynamicData

class DynamicFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicForm
        fields = '__all__'

class DynamicDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicData
        fields = '__all__'