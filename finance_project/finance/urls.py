from django.urls import path
from . import views

urlpatterns = [
    path('records/', views.get_all_records),
    path('records/create/', views.create_record),
    path('records/filter/', views.get_filtered_records),
    path('records/dashboard/', views.dashboard_summary),
    path('records/<int:record_id>/update/', views.update_record),
    path('records/<int:record_id>/delete/', views.delete_record),
]
