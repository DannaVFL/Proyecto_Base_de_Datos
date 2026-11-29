import time
from pyspark.sql import functions as F

# Configuración del experimento
volumenes = [10000, 50000, 100000]
particiones = 4
repeticiones = 5

# Calentamiento previo del entorno
spark.range(1000, numPartitions=particiones) \
    .agg(F.sum("id")).collect()

# Listas para almacenar resultados
resultados_bigdata = []
detalle_bigdata = []

# Ejecución de los tres escenarios
for volumen in volumenes:

    tiempos = []

    for repeticion in range(repeticiones):

        inicio = time.perf_counter()

        # Generación de registros
        df = spark.range(
            0, volumen, 1, particiones
        )

        # Procesamiento y agregación
        resultado = df.agg(
            F.count("*").alias("total_registros"),
            F.sum("id").alias("suma_ids")
        ).collect()

        fin = time.perf_counter()
        duracion = fin - inicio

        tiempos.append(duracion)

        # Registro de cada medición individual
        detalle_bigdata.append((
            volumen,
            particiones,
            repeticion + 1,
            round(duracion, 4)
        ))

    # Cálculo de indicadores por escenario
    promedio = sum(tiempos) / len(tiempos)
    tiempo_minimo = min(tiempos)
    tiempo_maximo = max(tiempos)

    resultados_bigdata.append((
        volumen,
        particiones,
        repeticiones,
        round(promedio, 4),
        round(tiempo_minimo, 4),
        round(tiempo_maximo, 4)
    ))

# Tabla resumen
tabla_resultados = spark.createDataFrame(
    resultados_bigdata,
    [
        "Registros",
        "Particiones",
        "Repeticiones",
        "Tiempo_promedio_segundos",
        "Tiempo_minimo_segundos",
        "Tiempo_maximo_segundos"
    ]
)

display(tabla_resultados)

# Tabla de mediciones individuales
tabla_detalle = spark.createDataFrame(
    detalle_bigdata,
    [
        "Registros",
        "Particiones",
        "Repeticion",
        "Tiempo_segundos"
    ]
)

display(tabla_detalle)
