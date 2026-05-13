import random
from datetime import timedelta
# pyrefly: ignore [missing-import]
from django.core.management.base import BaseCommand
# pyrefly: ignore [missing-import]
from django.utils import timezone
from appointments.models import Doctor, Patient, MedicalAppointment

class Command(BaseCommand):
    help = 'Seeds the database with initial data for testing and development'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before seeding',
        )
        parser.add_argument(
            '--count',
            type=int,
            default=10,
            help='Number of patients to create'
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write('Clearing existing data...')
            MedicalAppointment.objects.all().delete()
            Doctor.objects.all().delete()
            Patient.objects.all().delete()

        self.stdout.write('Seeding Doctors...')
        doctor_specialties = ['Cardiology', 'Neurology', 'Pediatrics', 'Orthopedics', 'General Practice']
        doctor_names = ['Alice Smith', 'Bob Johnson', 'Charlie Brown', 'David Lee', 'Eva Garcia']
        
        doctors = []
        for i, name in enumerate(doctor_names):
            doc, created = Doctor.objects.get_or_create(
                email=f"doctor{i}@example.com",
                defaults={
                    'full_name': name,
                    'specialty': doctor_specialties[i % len(doctor_specialties)]
                }
            )
            doctors.append(doc)

        self.stdout.write(f'Created/Found {len(doctors)} doctors.')

        self.stdout.write('Seeding Patients...')
        patient_first_names = ['John', 'Jane', 'Michael', 'Sarah', 'William', 'Emily', 'James', 'Olivia']
        patient_last_names = ['Doe', 'Miller', 'Davis', 'Wilson', 'Moore', 'Taylor', 'Anderson', 'Thomas']

        patients = []
        count = options['count']
        for i in range(count):
            first = random.choice(patient_first_names)
            last = random.choice(patient_last_names)
            email = f"patient_{first.lower()}_{last.lower()}_{i}@example.com"
            dob = timezone.now().date() - timedelta(days=random.randint(365*5, 365*80))
            
            patient, created = Patient.objects.get_or_create(
                email=email,
                defaults={
                    'full_name': f"{first} {last}",
                    'date_of_birth': dob
                }
            )
            patients.append(patient)
            
        self.stdout.write(f'Created/Found {len(patients)} patients.')

        self.stdout.write('Seeding Appointments...')
        reasons = ['Routine Checkup', 'Fever', 'Back Pain', 'Headache', 'Vaccination', 'Consultation']
        
        now = timezone.now()
        appointments_created = 0
        
        for patient in patients:
            # Create 1 to 3 appointments per patient
            num_appointments = random.randint(1, 3)
            for _ in range(num_appointments):
                doctor = random.choice(doctors)
                
                # Random time between now and 30 days in the future
                # Or past appointments
                days_offset = random.randint(-10, 30)
                hours_offset = random.randint(9, 16) # 9 AM to 4 PM
                appointment_date = (now + timedelta(days=days_offset)).replace(
                    hour=hours_offset, minute=0, second=0, microsecond=0
                )
                
                status = MedicalAppointment.Status.SCHEDULED
                if days_offset < 0:
                    status = random.choice([MedicalAppointment.Status.COMPLETED, MedicalAppointment.Status.CANCELLED])
                
                # Check constraint (doctor shouldn't have overlapping appointments at the exact same hour)
                if not MedicalAppointment.objects.filter(doctor=doctor, appointment_date=appointment_date).exists():
                    MedicalAppointment.objects.create(
                        doctor=doctor,
                        patient=patient,
                        appointment_date=appointment_date,
                        reason=random.choice(reasons),
                        status=status
                    )
                    appointments_created += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {appointments_created} appointments.'))
