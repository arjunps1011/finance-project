from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login),
    path('create/', views.create_user),
    path('all/', views.get_all_users),
    path('<int:user_id>/update/', views.update_user),
]
