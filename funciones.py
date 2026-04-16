import random

def generar_registros(cantidad):
    nombres = ["Laura Gómez", "Juan Pérez", "Ana Torres", "Carlos Díaz", "Sofía Rojas"]
    mascotas = ["Max", "Luna", "Rocky", "Nala", "Toby"]
    servicios = ["Baño", "Vacunación", "Consulta general", "Desparasitación", "Corte de uñas"]

    registros = []

    for i in range(cantidad):
        registro = {
            "id": i + 1,
            "cliente": random.choice(nombres),
            "mascota": random.choice(mascotas),
            "servicio": random.choice(servicios),
            "costo": random.randint(30000, 120000),
            "calificacion": round(random.uniform(1, 5), 1)
        }
        registros.append(registro)

    return registros

def calcular_promedio(registros):
    suma = 0

    for r in registros:
        suma += float(r["calificacion"])

    return suma / len(registros)

def clasificar_calificacion(calificacion):
    if calificacion >= 4.5:
        return "Excelente"
    elif calificacion >= 3.5:
        return "Buena"
    elif calificacion >= 2.5:
        return "Regular"
    else:
        return "Crítica"

def contar_clasificaciones(registros):
    conteo = {
        "Excelente": 0,
        "Buena": 0,
        "Regular": 0,
        "Crítica": 0
    }

    for r in registros:
        categoria = clasificar_calificacion(float(r["calificacion"]))
        conteo[categoria] += 1

    return conteo

def contar_servicios(registros):
    conteo = {}

    for r in registros:
        servicio = r["servicio"]

        if servicio in conteo:
            conteo[servicio] += 1
        else:
            conteo[servicio] = 1

    return conteo

def mejor_servicio(registros):
    suma = {}
    cantidad = {}

    for r in registros:
        servicio = r["servicio"]
        calificacion = float(r["calificacion"])

        if servicio in suma:
            suma[servicio] += calificacion
            cantidad[servicio] += 1
        else:
            suma[servicio] = calificacion
            cantidad[servicio] = 1

    promedios = {}

    for servicio in suma:
        promedios[servicio] = suma[servicio] / cantidad[servicio]

    mejor = max(promedios, key=promedios.get)

    return mejor, promedios[mejor]