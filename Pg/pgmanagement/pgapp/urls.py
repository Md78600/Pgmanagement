from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('manage/', views.manage_pg, name='manage_pg'), # ensure this matches the function name
    path('delete-room/<int:pk>/', views.delete_room, name='delete_room'),
    path('mark-paid/<int:pk>/', views.mark_as_paid, name='mark_as_paid'),
    path('delete-resident/<int:pk>/', views.delete_resident, name='delete_resident'),
]