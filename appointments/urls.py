from django.urls import path
from .views import (
    DoctorCreateView, 
    PatientCreateView, 
    AppointmentCreateView,
    AppointmentListView,
    DoctorAppointmentListView
)

urlpatterns = [
    # Endpoints de creación (POST)
    path('doctors/create/', DoctorCreateView.as_view(), name='doctor-create'),
    path('patients/create/', PatientCreateView.as_view(), name='patient-create'),
    path('appointments/create/', AppointmentCreateView.as_view(), name='appointment-create'),
    
    # Endpoints de consulta (GET)
    path('appointments/', AppointmentListView.as_view(), name='appointment-list'),
    path('doctors/<int:doctor_id>/appointments/', DoctorAppointmentListView.as_view(), name='doctor-appointments'),
]
