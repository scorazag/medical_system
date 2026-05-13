from django.contrib import admin
from .models import Doctor, Patient, MedicalAppointment

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'specialty', 'email')
    search_fields = ('full_name', 'specialty')

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'date_of_birth')
    search_fields = ('full_name', 'email')

@admin.register(MedicalAppointment)
class MedicalAppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'appointment_date', 'status')
    list_filter = ('status', 'appointment_date', 'doctor')
    search_fields = ('doctor__full_name', 'patient__full_name')
    date_hierarchy = 'appointment_date'
