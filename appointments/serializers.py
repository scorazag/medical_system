from rest_framework import serializers
from .models import MedicalAppointment, Doctor, Patient

class AppointmentSerializer(serializers.ModelSerializer):
    doctor_name = serializers.ReadOnlyField(source='doctor.full_name')
    patient_name = serializers.ReadOnlyField(source='patient.full_name')

    class Meta:
        model = MedicalAppointment
        fields = [
            'id', 'doctor', 'doctor_name', 'patient', 
            'patient_name', 'appointment_date', 'reason', 'status'
        ]

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'
