# Medical System API

A Django-based medical system application providing a RESTful API to manage Doctors, Patients, and Medical Appointments. Built with Django REST Framework (DRF) and designed to run inside Docker.

## Features

- **Models**: `Doctor`, `Patient`, `MedicalAppointment`.
- **API**: Full REST API endpoints to list and create records.
- **Productivity Toolkit**: Includes `django-extensions` and `werkzeug` for an enhanced developer experience (like `runserver_plus`).
- **Database**: PostgreSQL ready (`psycopg2-binary`).
- **Testing**: Includes APITestCase coverage for endpoints.

## Prerequisites

- Docker and Docker Compose (if running via Docker)
- Python 3.12+ (if running locally without Docker)

## Setup and Installation

### Using Docker (Recommended)

1. Build and start the containers:
   ```bash
   docker-compose up --build
   ```

2. The API should now be accessible at `http://localhost:8000/api/`.

### Local Setup (For Development/IDE Support)

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables by creating a `.env` file.

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Run the development server (you can use `runserver_plus` from `django-extensions` for better debugging):
   ```bash
   python manage.py runserver_plus
   ```

## API Endpoints

All endpoints are prefixed with `/api/`.

### Queries (GET)
- `GET /api/appointments/` - List all scheduled, completed, and cancelled medical appointments. Includes nested doctor and patient information.
- `GET /api/doctors/<int:doctor_id>/appointments/` - List all appointments for a specific doctor.

### Mutations (POST)
- `POST /api/doctors/create/` - Create a new Doctor record. Required fields: `full_name`, `specialty`, `email`.
- `POST /api/patients/create/` - Create a new Patient record. Required fields: `full_name`, `email`, `date_of_birth`.
- `POST /api/appointments/create/` - Schedule a new Medical Appointment. Required fields: `doctor`, `patient`, `appointment_date`, `reason`, `status`.

## Project Structure

- `core/`: Main project settings, configuration, and root routing (`/api/`).
- `appointments/`: App containing the main business logic, models, DRF views, serializers, tests, and API routes.
- `manage.py`: Django's command-line utility.
- `requirements.txt`: Python dependencies (organized by Base, Database, API, and Productivity).
- `Dockerfile` & `docker-compose.yml`: Configuration for running the app in Docker.
