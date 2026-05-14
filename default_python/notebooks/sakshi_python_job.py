import pyspark.sql.functions as F

print("Sakshi Python Job Starting...")

# Read data
df = spark.sql(
    "SELECT * FROM sakshi_catalog.sakshi_schema.employees"
)
df.show()

# Add columns
df_enriched = df \
    .withColumn("salary_in_lakhs",
                F.round(F.col("salary") / 100000, 2)) \
    .withColumn("salary_grade",
                F.when(F.col("salary") >= 100000, "High")
                 .when(F.col("salary") >= 50000, "Medium")
                 .otherwise("Low")) \
    .withColumn("processed_date", F.current_date())

df_enriched.show()

# Save
df_enriched.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "sakshi_catalog.sakshi_schema.employees_processed"
    )
print("Python job complete!")
