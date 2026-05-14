import dlt
from pyspark.sql.functions import *

@dlt.table(name="bronze_employees",
           comment="Raw employee data")
def bronze_employees():
    return spark.sql(
        "SELECT * FROM sakshi_catalog.sakshi_schema.employees"
    )

@dlt.table(name="silver_employees",
           comment="Cleaned employee data")
@dlt.expect("valid_salary", "salary > 0")
def silver_employees():
    return (
        dlt.read("bronze_employees")
        .filter(col("salary") > 0)
        .withColumn("salary_in_lakhs",
                    col("salary") / 100000)
    )

@dlt.table(name="gold_employee_summary",
           comment="Final business ready data")
def gold_employee_summary():
    return dlt.read("silver_employees")
