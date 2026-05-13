from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Doctor, Patient, MedicalAppointment
from django.utils import timezone

class AppointmentTests(APITestCase):

    def setUp(self):
        # El setUp es tu "before :each" de RSpec
        self.doctor = Doctor.objects.create(
            full_name="Gregory House",
            specialty="Diagnostics",
            email="house@princeton.com"
        )
        self.patient = Patient.objects.create(
            full_name="James Wilson",
            email="wilson@princeton.com",
            date_of_birth="1970-01-01"
        )
        self.create_url = reverse('appointment-create')

    def test_create_appointment_success(self):
        """Valida el Happy Path de creación de cita"""
        data = {
            "doctor": self.doctor.id,
            "patient": self.patient.id,
            "appointment_date": "2026-06-01T10:00:00Z",
            "reason": "Chequeo de rutina"
        }
        response = self.client.post(self.create_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MedicalAppointment.objects.count(), 1)

    def test_unique_constraint_doctor_time(self):
        """Valida que no se puedan agendar dos citas al mismo tiempo con el mismo doctor"""
        appointment_date = "2026-06-01T10:00:00Z"
        
        # Creamos la primera cita directamente
        MedicalAppointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=appointment_date,
            reason="Primera cita"
        )

        # Intentamos agendar OTRA cita con el mismo doctor y misma hora vía API
        data = {
            "doctor": self.doctor.id,
            "patient": self.patient.id,
            "appointment_date": appointment_date,
            "reason": "Segunda cita (intento de duplicado)"
        }
        
        response = self.client.post(self.create_url, data, format='json')

        # DRF debería detectar el error de integridad y devolver 400
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        # Verificamos que solo exista la primera cita en la DB
        self.assertEqual(MedicalAppointment.objects.count(), 1)
