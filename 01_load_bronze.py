# Databricks notebook source
# Generates synthetic food-delivery data into Bronze Delta tables.
from pyspark.sql import functions as F

spark.sql("CREATE SCHEMA IF NOT EXISTS workspace.orders_bronze")
N = 1_000_000

orders = spark.range(N).select(
    F.col("id").alias("order_id"),
    (F.rand(1) * 50000).cast("int").alias("customer_id"),
    F.element_at(F.array(*[F.lit(c) for c in ["Bangalore", "Hyderabad", "Pune"]]),
                 (F.rand(2) * 3).cast("int") + 1).alias("city"),
    F.date_add(F.lit("2026-01-01"), (F.rand(3) * 180).cast("int")).alias("order_date"),
    F.round(F.rand(4) * 900 + 100, 2).alias("amount"),
)
# Deliberate duplicates, so the staging layer has something to clean
orders = orders.unionByName(orders.sample(0.01, seed=5))

payments = spark.range(N).select(
    F.col("id").alias("order_id"),
    F.when(F.rand(6) < 0.95, "SUCCESS").otherwise("FAILED").alias("payment_status"),
)
deliveries = spark.range(N).select(
    F.col("id").alias("order_id"),
    (F.rand(7) * 50 + 10).cast("int").alias("delivery_minutes"),
)

for name, df in [("orders", orders), ("payments", payments), ("deliveries", deliveries)]:
    df.write.mode("overwrite").saveAsTable(f"workspace.orders_bronze.{name}")
