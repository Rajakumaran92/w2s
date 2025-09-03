from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from .models import DynamicForm, DynamicData
from .forms import DynamicFormBuilder
from .serializers import DynamicDataSerializer
import uuid

class DynamicFormView(APIView):
    def post(self, request):
        try:
            if not request.data:
                return Response(
                    {"status": "error", "message": "No data provided"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Generate a unique ID for this submission
            submission_id = str(uuid.uuid4())[:8]
            
            # Save each field from the request data
            saved_data = {}
            for field_name, field_value in request.data.items():
                data = DynamicData.objects.create(
                    field_name=field_name,
                    field_value=str(field_value),
                    form_submission_id=submission_id
                )
                saved_data[field_name] = field_value
            
            # Return the saved data in JSON format
            response_data = {
                "status": "success",
                "id": submission_id,
                "data": saved_data
            }
            return Response(response_data, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, name=None):
        try:
            if name:
                # Find the record with the given name (case-insensitive)
                name_data = DynamicData.objects.filter(
                    field_name='name',
                    field_value__iexact=name  # case-insensitive match
                ).first()

                if not name_data:
                    # Get list of available names for helpful error message
                    available_names = DynamicData.objects.filter(
                        field_name='name'
                    ).values_list('field_value', flat=True)
                    
                    return Response({
                        "status": "error",
                        "message": f"No data found for name: {name}",
                        "available_names": list(available_names),
                        "hint": "First create data using POST method with JSON data"
                    }, status=status.HTTP_404_NOT_FOUND)

                # Get all data from the same submission
                related_data = DynamicData.objects.filter(
                    form_submission_id=name_data.form_submission_id
                )

                # Format the data
                person_data = {}
                for data in related_data:
                    person_data[data.field_name] = data.field_value

                return Response({
                    "status": "success",
                    "data": person_data
                })

            else:
                # Get all unique creation times
                creation_times = DynamicData.objects.values_list(
                    'created_at', flat=True
                ).distinct()

                # Collect all records grouped by creation time
                all_records = []
                for time in creation_times:
                    record_data = {}
                    time_records = DynamicData.objects.filter(created_at=time)
                    for data in time_records:
                        record_data[data.field_name] = data.field_value
                    all_records.append(record_data)

                return Response({
                    "status": "success",
                    "count": len(all_records),
                    "data": all_records
                })

        except Exception as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
