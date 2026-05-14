import pyspark.sql.functions as F
df = spark.sql('SELECT * FROM sakshi_catalog.sakshi_schema.employees')
df.show()
df_enriched = df.withColumn('salary_in_lakhs', F.round(F.col('salary')/100000, 2)).withColumn('processed_date', F.current_date())
df_enriched.write.format('delta').mode('overwrite').saveAsTable('sakshi_catalog.sakshi_schema.employees_processed')
print('Done!')
