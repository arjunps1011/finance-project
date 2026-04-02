from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import *
import jwt
from datetime import datetime, timedelta
from drf_spectacular.utils import extend_schema
import os

SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'arjunps10231231ewacw')


@extend_schema(request=LoginSerializer, responses={200: LoginResponseSerializer, 400: ErrorSerializer, 403: ErrorSerializer, 404: ErrorSerializer, 500: ErrorSerializer})
@api_view(['POST'])
def login(request):
    try:
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        user = User.objects.get(email=email, password=password)
        if not user.is_active:
            return Response({'error': 'user is inactive'}, status=status.HTTP_403_FORBIDDEN)
        token = jwt.encode({
            'id': user.id,
            'role': user.role,
            'exp': datetime.utcnow() + timedelta(hours=24)
        }, SECRET_KEY, algorithm='HS256')
        return Response({'token': token}, status=status.HTTP_200_OK)
    except User.DoesNotExist:
        return Response({'error': 'user not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@extend_schema(request=UserSerializer, responses={201: UserSerializer, 400: ErrorSerializer, 500: ErrorSerializer})
@api_view(['POST'])
def create_user(request):
    try:
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'user created'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@extend_schema(responses={200: UserSerializer(many=True), 500: ErrorSerializer})
@api_view(['GET'])
def get_all_users(request):
    try:
        all_users = User.objects.all()
        serializer = UserSerializer(all_users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@extend_schema(request=UpdateUserSerializer, responses={200: UserSerializer, 400: ErrorSerializer, 404: ErrorSerializer, 500: ErrorSerializer})
@api_view(['PUT'])
def update_user(request, user_id):
    try:
        update_serializer = UpdateUserSerializer(data=request.data)
        if not update_serializer.is_valid():
            return Response(update_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.get(id=user_id)
        serializer = UserSerializer(user, data=update_serializer.validated_data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'user updated successfully'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except User.DoesNotExist:
        return Response({'error': 'user not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
