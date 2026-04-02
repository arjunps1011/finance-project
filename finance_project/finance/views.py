from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import FinancialRecord
from .serializers import *
from datetime import date
from drf_spectacular.utils import extend_schema

@extend_schema(request=finance_serializer,responses={200:ResponseSerializer,400: ErrorSerializer, 403: ErrorSerializer, 404: ErrorSerializer, 500: ErrorSerializer})
@api_view(['POST'])
def create_record(request):
    try:
        serializer = finance_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'record created'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@extend_schema(request=finance_serializer,responses={200:ResponseSerializer,400: ErrorSerializer,401: ErrorSerializer, 403: ErrorSerializer, 404: ErrorSerializer, 500: ErrorSerializer})
@api_view(['GET'])
def get_all_records(request):
    try:
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 10))
        start = (page - 1) * page_size
        end = start + page_size
        all_records = FinancialRecord.objects.filter(is_deleted=False)[start:end]
        serializer = finance_serializer(all_records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@extend_schema(request=finance_serializer,responses={200:ResponseSerializer,400: ErrorSerializer, 403: ErrorSerializer, 404: ErrorSerializer, 500: ErrorSerializer})
@api_view(['PUT'])
def update_record(request, record_id):
    try:
        record = FinancialRecord.objects.get(id=record_id)
        serializer = finance_serializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'record updated successfully'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except FinancialRecord.DoesNotExist:
        return Response({'error': 'record not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT'])
def delete_record(request, record_id):
    try:
        record = FinancialRecord.objects.filter(id=record_id, is_deleted=False).first()
        if not record:
            return Response({'error': 'record not found'}, status=status.HTTP_404_NOT_FOUND)
        record.is_deleted = True
        record.save()
        return Response({'msg': 'record deleted successfully'}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def get_filtered_records(request):
    try:
        records = FinancialRecord.objects.filter(is_deleted=False)
        type = request.query_params.get('type')
        category = request.query_params.get('category')
        date_filter = request.query_params.get('date')
        if type:
            records = records.filter(type=type)
        if category:
            records = records.filter(category=category)
        if date_filter:
            records = records.filter(date=date_filter)
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 10))
        start = (page - 1) * page_size
        end = start + page_size
        records = records[start:end]
        serializer = finance_serializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def dashboard_summary(request):
    try:
        all_records = FinancialRecord.objects.filter(is_deleted=False)

        total_income = 0
        total_expense = 0
        for r in all_records:
            if r.type == 'income':
                total_income += r.amount
            else:
                total_expense += r.amount
        net_balance = total_income - total_expense

        category_totals = {}
        for r in all_records:
            key = f"{r.category} ({r.type})"
            if key not in category_totals:
                category_totals[key] = 0
            category_totals[key] += r.amount

        recent_activity_data = FinancialRecord.objects.order_by('-date')[:5]
        recent_activity = finance_serializer(recent_activity_data, many=True).data

        today = date.today()
        monthly_trends = {}
        for r in all_records:
            if r.date.year == today.year:
                month = r.date.month
                if month not in monthly_trends:
                    monthly_trends[month] = {'income': 0, 'expense': 0}
                monthly_trends[month][r.type] += r.amount

        return Response({
            'total_income': total_income,
            'total_expense': total_expense,
            'net_balance': net_balance,
            'category_totals': category_totals,
            'recent_activity': recent_activity,
            'monthly_trends': monthly_trends
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
