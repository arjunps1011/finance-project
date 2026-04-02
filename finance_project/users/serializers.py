from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


class LoginResponseSerializer(serializers.Serializer):
    token = serializers.CharField()


class UpdateUserSerializer(serializers.Serializer):
    role = serializers.ChoiceField(choices=['admin', 'analyst', 'viewer'], required=False)
    is_active = serializers.BooleanField(required=False)


class ErrorSerializer(serializers.Serializer):
    error = serializers.CharField()