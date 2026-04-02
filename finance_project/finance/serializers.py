from rest_framework import serializers
from .models import FinancialRecord

class finance_serializer(serializers.ModelSerializer):
    class Meta:
        model=FinancialRecord
        fields='__all__'    

class ErrorSerializer(serializers.Serializer):
    error = serializers.CharField()

class ResponseSerializer(serializers.Serializer):
    message = serializers.CharField()
    data = serializers.JSONField()

