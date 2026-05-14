import dlt
from pyspark.sql.functions import *

@dlt.table(name='bronze_employees')
def bronze_employees():
    return spark.sql('SELECT * FROM sakshi_catalog.sakshi_schema.employees')

@dlt.table(name='silver_employees')
@dlt.expect('valid_salary', 'salary > 0')
def silver_employees():
    return dlt.read('bronze_employees').filter(col('salary') > 0)

@dlt.table(name='gold_employee_summary')
def gold_employee_summary():
    return dlt.read('silver_employees')
