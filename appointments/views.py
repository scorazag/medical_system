from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Doctor, Patient, MedicalAppointment
from .serializers import DoctorSerializer, PatientSerializer, AppointmentSerializer
from .selectors import get_all_doctors_raw

# --- DRF VIEWS ---
class AppointmentListView(generics.ListAPIView):
    queryset = MedicalAppointment.objects.all().select_related('doctor', 'patient')
    serializer_class = AppointmentSerializer

class DoctorAppointmentListView(generics.ListAPIView):
    serializer_class = AppointmentSerializer

    def get_queryset(self):
        doctor_id = self.kwargs['doctor_id']
        return MedicalAppointment.objects.filter(doctor_id=doctor_id).select_related('doctor', 'patient')

class DoctorRawListView(APIView):
    def get(self, request):
        # Usamos la función que tiene el "SELECT * FROM..."
        doctors = get_all_doctors_raw()
        return Response(doctors)

class DoctorCreateView(generics.CreateAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

class PatientCreateView(generics.CreateAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class AppointmentCreateView(generics.CreateAPIView):
    queryset = MedicalAppointment.objects.all()
    serializer_class = AppointmentSerializer

# --- VANILLA VIEWS (Commented Out) ---
"""
def vanilla_appointment_list(request):
    appointments = MedicalAppointment.objects.all().values(
        'id', 'doctor__full_name', 'patient__full_name', 'appointment_date', 'status'
    )
    return JsonResponse(list(appointments), safe=False)
"""
