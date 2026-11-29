SELECT 'stg_citas' AS tabla, COUNT(*) AS filas FROM dbo.stg_citas
UNION ALL SELECT 'Fact_Citas', COUNT(*) FROM dbo.Fact_Citas
UNION ALL SELECT 'Dim_Tiempo', COUNT(*) FROM dbo.Dim_Tiempo
UNION ALL SELECT 'Exp_Fact_960', COUNT(*) FROM dbo.Exp_Fact_960
UNION ALL SELECT 'Exp_Fact_10k', COUNT(*) FROM dbo.Exp_Fact_10k
UNION ALL SELECT 'Exp_Fact_100k', COUNT(*) FROM dbo.Exp_Fact_100k;

SELECT DB_NAME() AS base_de_datos, @@VERSION AS version_sql_server;