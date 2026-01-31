# Proyecto 5 - Ejercicio integrador

Este proyecto está desarrollado en Python. Analiza registros de operaciones internas en una organización. Procesa sólo registros válidos.

- Reglas:
    - El estado de cada registro deber ser "valido"
    - Las tareas mayores a 0
    - La criticidad debe ser "media" o "alta"
    - Los registros con claves faltantes se ignoran


# Retorno

    - Un diccionario con un informe final por equipo con el total de tareas, cantidad de registros válidos, maximo y promedio de tareas.
    
    
# Estructura de salida:

    {
        "IT": {
            "total_tareas": int,
            "registros_contados": int,
            "max_tareas": int,
            "promedio_tareas": float
        }
    }

# Ejemplo de uso

``` python

# Crear un archivo nuevo en la misma carpeta, por ejemplo test.py
from ejercicio_integrador.py import registro_operaciones

operaciones = [
    {"equipo": "IT", "tareas": 3, "criticidad": "media", "estado": "valido"},
    {"equipo": "Soporte", "tareas": 1, "criticidad": "baja", "estado": "valido"},
    {"equipo": "IT", "tareas": 5, "criticidad": "alta", "estado": "valido"},
    {"equipo": "RRHH", "tareas": 2, "criticidad": "media", "estado": "invalido"},
    {"equipo": "Logística", "tareas": 4, "criticidad": "alta", "estado": "valido"},
    {"equipo": "IT", "tareas": 2, "criticidad": "media", "estado": "valido"},
    {"equipo": "Soporte", "tareas": 3, "criticidad": "alta", "estado": "valido"},
    {"equipo": "Logística", "tareas": 1, "criticidad": "media", "estado": "valido"},
]

resultado_final = registro_operaciones(operaciones)

print(resultado_final) #Salida esperada {'IT': {'total_tareas': 10, 'registros_contados': 3, 'max_tareas': 5, 'promedio_tareas': 3.3333333333333335}, 'Logística': {'total_tareas': 5, 'registros_contados': 2, 'max_tareas': 4, 'promedio_tareas': 2.5}, 'Soporte': {'total_tareas': 3, 'registros_contados': 1, 'max_tareas': 3, 'promedio_tareas': 3.0}}

```
