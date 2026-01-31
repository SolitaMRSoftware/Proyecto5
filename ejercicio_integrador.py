def registro_operaciones (lista_operaciones):


    """Analiza registros de operaciones internas en una organización. Procesa sólo registros válidos.

    - Reglas:
        - el estado de cada registro deber ser "valido"
        - las tareas > 0
        - la criticidad debe ser "media" o "alta"
        - los registros con claves faltantes se ignorar


    # Retorno

    - Un diccionario por equipo con la siguiente estructura:


    {
        "IT": {
            "total_tareas": int,
            "registros_contados": int,
            "max_tareas": int,
            "promedio_tareas": float
        }
    }

    """


    if not lista_operaciones:
        return {}
    
    informe = {}

    for op in lista_operaciones:

        if "equipo" not in op or "tareas" not in op or "criticidad" not in op or "estado" not in op:
            continue

        if op["estado"] == "valido" and op["tareas"] > 0 and (op["criticidad"] == "media" or op["criticidad"] == "alta"):


            equipo = op["equipo"]
            tareas = op["tareas"]
            

            if equipo not in informe:

                informe[equipo] = {"total_tareas": tareas,
                                    "registros_contados": 1,
                                    "max_tareas": tareas}
                
            else:
                informe[equipo]["total_tareas"] += tareas
                informe[equipo]["registros_contados"] +=1

                if tareas > informe[equipo]["max_tareas"]:
                    informe[equipo]["max_tareas"] = tareas

    
    for equipo in informe:

        t_tareas = informe[equipo]["total_tareas"]
        t_registros = informe[equipo]["registros_contados"]

        promedio = t_tareas / t_registros

        informe[equipo]["promedio_tareas"] = promedio


    return informe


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

print(resultado_final)