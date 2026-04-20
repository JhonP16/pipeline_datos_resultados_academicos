# Databricks notebook source
# Objetivo: limpiar, normalizar y validar datos Bronze a Silver.

from pyspark.sql import functions as F

SOURCE_TABLE = dbutils.widgets.get("source_table")
TARGET_TABLE = dbutils.widgets.get("target_table")

bronze_df = spark.table(SOURCE_TABLE)

silver_df = (
    bronze_df.withColumn("parental_involvement", F.lower(F.trim(F.col("parental_involvement"))))
    .withColumn(
        "access_to_learning_resources",
        F.lower(F.trim(F.col("access_to_learning_resources"))),
    )
    .withColumn(
        "extracurricular_activities",
        F.lower(F.trim(F.col("extracurricular_activities"))),
    )
    .withColumn("motivation_level", F.lower(F.trim(F.col("motivation_level"))))
    .withColumn("internet_access", F.lower(F.trim(F.col("internet_access"))))
    .withColumn("attendance", F.col("attendance").cast("double"))
    .withColumn("previous_scores", F.col("previous_scores").cast("double"))
    .withColumn("studied_hours", F.col("studied_hours").cast("double"))
    .withColumn("sleep_hours", F.col("sleep_hours").cast("double"))
    .withColumn("exam_score", F.col("exam_score").cast("double"))
    .withColumn("socioeconomic_level", F.col("socioeconomic_level").cast("int"))
)

silver_df = silver_df.filter(
    (F.col("attendance") <= 100)
    & (F.col("previous_scores") <= 5)
    & F.col("event_id").isNotNull()
    & F.col("exam_score").isNotNull()
)

silver_df = silver_df.dropDuplicates(["event_id"])

(
    silver_df.write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(TARGET_TABLE)
)

print(f"Silver actualizado: {TARGET_TABLE}")
