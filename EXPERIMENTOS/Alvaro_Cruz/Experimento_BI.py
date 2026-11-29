
# EXPERIMENTO 1: BI
# Validación de consistencia de indicadores de citas médicas

from pyspark.sql import functions as F

# 1. Crear datos sintéticos de prueba
datos = [
    (1, "2026-05-10", "Cardiología", "Atendida", 1),
    (2, "2026-05-10", "Pediatría", "Programada", 1),
    (3, "2026-05-11", "Medicina General", "Atendida", 1),
    (4, "2026-05-12", "Dermatología", "Cancelada", 1),
    (5, "2026-05-13", "Neurología", "Atendida", 1)
]

columnas = [
    "id_cita", "fecha", "especialidad",
    "estado", "cantidad_citas"
]

df_citas = spark.createDataFrame(datos, columnas)

# 2. Crear una vista temporal
df_citas.createOrReplaceTempView("citas_medicas")

# 3. Escenario 1: total general
total_general = spark.sql("""
    SELECT SUM(cantidad_citas) AS total_general
    FROM citas_medicas
""")

print("ESCENARIO 1: TOTAL GENERAL")
display(total_general)

# 4. Escenario 2: citas por especialidad
por_especialidad = spark.sql("""
    SELECT especialidad,
           SUM(cantidad_citas) AS total_citas
    FROM citas_medicas
    GROUP BY especialidad
    ORDER BY especialidad
""")

print("ESCENARIO 2: CITAS POR ESPECIALIDAD")
display(por_especialidad)

# 5. Escenario 3: comparar ambos resultados
total_agrupado = (
    por_especialidad
    .agg(F.sum("total_citas").alias("total_agrupado"))
)

comparacion = total_general.crossJoin(total_agrupado)

comparacion = comparacion.withColumn(
    "coinciden",
    F.col("total_general") == F.col("total_agrupado")
)

print("ESCENARIO 3: COMPARACION")
display(comparacion)
