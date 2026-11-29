# Experimentación individual - Alvaro Cruz

Responsable: Frank Alvaro Cruz Urquizo

Proyecto: Solución BI y Big Data para la Gestión de Citas Médicas.

Esta carpeta contiene los códigos fuente, resultados, informes y evidencias de ejecución correspondientes a la experimentación individual.

## Experimento 4 – Big Data

### Objetivo
Evaluar el comportamiento del procesamiento de Apache Spark frente a diferentes volúmenes de datos.

### Configuración experimental
- Tecnología: Apache Spark mediante PySpark.
- Entorno: Databricks.
- Volúmenes evaluados: 10 000, 50 000 y 100 000 registros.
- Particiones: 4.
- Repeticiones por escenario: 5.
- Total de mediciones: 15.
- Operación: generación de registros y agregación mediante COUNT y SUM.

### Mediciones individuales

| Registros | Repetición | Tiempo (s) |
|---:|---:|---:|
| 10 000  | 1 | 0.3544 |
| 10 000  | 2 | 0.3177 |
| 10 000  | 3 | 0.3422 |
| 10 000  | 4 | 0.3445 |
| 10 000  | 5 | 0.3404 |
| 50 000  | 1 | 0.3234 |
| 50 000  | 2 | 0.3099 |
| 50 000  | 3 | 0.3311 |
| 50 000  | 4 | 0.3835 |
| 50 000  | 5 | 0.3098 |
| 100 000 | 1 | 0.2902 |
| 100 000 | 2 | 0.2977 |
| 100 000 | 3 | 0.3106 |
| 100 000 | 4 | 0.3223 |
| 100 000 | 5 | 0.2871 |

### Resultados resumidos

| Registros | Promedio (s) | Mínimo (s) | Máximo (s) |
|---:|---:|---:|---:|
| 10 000 | 0.3398 | 0.3177 | 0.3544 |
| 50 000 | 0.3315 | 0.3098 | 0.3835 |
| 100 000 | 0.3016 | 0.2871 | 0.3223 |

### Evidencias de ejecución

**Experimento BI**

[Ver captura de resultados en Databricks](Evidencias/E07_Resultados_BI.png)

**Experimento Big Data**

[Ver captura de resultados en Databricks](Evidencias/E08_Resultados_BigData.png)

### Archivos del experimento
- `Experimento_Big_Data.py`: código fuente del experimento.
- `Evidencias/E08_Resultados_BigData.png`: resultados de la ejecución y mediciones individuales.
- [Experimento_BI.py](Experimento_BI.py): código fuente de validación de indicadores BI.
- [E07_Resultados_BI.png](Evidencias/E07_Resultados_BI.png): evidencia de ejecución y validación de indicadores.
