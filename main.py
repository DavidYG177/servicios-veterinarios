from funciones import (
    generar_registros,
    calcular_promedio,
    contar_clasificaciones,
    contar_servicios,
    mejor_servicio
)

datos = generar_registros(200)


promedio = calcular_promedio(datos)
clasificaciones = contar_clasificaciones(datos)
servicios = contar_servicios(datos)
mejor, promedio_mejor = mejor_servicio(datos)


print("TOTAL REGISTROS:", len(datos))
print("PROMEDIO GENERAL:", round(promedio, 2))
print("CLASIFICACIONES:", clasificaciones)
print("SERVICIOS:", servicios)
print("MEJOR SERVICIO:", mejor, "con promedio", round(promedio_mejor, 2))