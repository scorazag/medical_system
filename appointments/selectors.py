# appointments/selectors.py
from django.db import connection

def get_all_doctors_raw():
    """Consulta SQL pura para obtener doctores"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, full_name, specialty FROM appointments_doctor")
        # Esto nos devuelve una lista de tuplas
        rows = cursor.fetchall()
        
    # Lo convertimos a una lista de diccionarios para que sea útil
    return [
        {"id": row[0], "full_name": row[1], "specialty": row[2]} 
        for row in rows
    ]
