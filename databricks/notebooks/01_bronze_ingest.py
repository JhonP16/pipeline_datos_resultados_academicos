# Databricks notebook source
# Objetivo: ingerir CSV externo (Google Drive) a tabla Delta Bronze.

from pyspark.sql import functions as F

SOURCE_CSV_URL = dbutils.widgets.get("source_csv_url")
TARGET_TABLE = dbutils.widgets.get("target_table")

bronze_df = (
    spark.read.option("header", True)
    .option("inferSchema", True)
    .csv(SOURCE_CSV_URL)
    .withColumn("ingestion_ts", F.current_timestamp())
)

(
    bronze_df.write.format("delta")
    .mode("append")
    .option("mergeSchema", "true")
    .saveAsTable(TARGET_TABLE)
)

print(f"Bronze actualizado: {TARGET_TABLE}")
