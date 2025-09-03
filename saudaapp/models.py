from django.db import models

class DynamicForm(models.Model):
    field_name = models.CharField(max_length=100)
    field_type = models.CharField(max_length=50)
    is_required = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.field_name

class DynamicData(models.Model):
    field_name = models.CharField(max_length=100)
    field_value = models.TextField()
    form_submission_id = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.field_name}: {self.field_value}"
