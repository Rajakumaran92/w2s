from django.urls import path
from .views import DynamicFormView

urlpatterns = [
    path('dynamic-form/', DynamicFormView.as_view(), name='dynamic-form'),
    path('dynamic-form/<str:name>/', DynamicFormView.as_view(), name='dynamic-form-detail'),
]