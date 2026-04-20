# Databricks notebook source
# Objetivo: calcular KPIs de negocio en capa Gold.

SOURCE_TABLE = dbutils.widgets.get("source_table")
TARGET_TABLE = dbutils.widgets.get("target_table")

spark.sql(
    f"""
    CREATE OR REPLACE TEMP VIEW v_silver AS
    SELECT * FROM {SOURCE_TABLE}
    """
)

kpi_df = spark.sql(
    """
    SELECT
      motivation_level,
      socioeconomic_level,
      ROUND(AVG(exam_score), 2) AS avg_exam_score,
      ROUND(AVG(studied_hours), 2) AS avg_studied_hours,
      ROUND(AVG(attendance), 2) AS avg_attendance,
      COUNT(*) AS students_count,
      ROUND(CORR(studied_hours, exam_score), 4) AS corr_study_exam
    FROM v_silver
    GROUP BY motivation_level, socioeconomic_level
    """
)

(
    kpi_df.write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(TARGET_TABLE)
)

print(f"Gold actualizado: {TARGET_TABLE}")
