from pyspark.sql import SparkSession
import os

os.environ["HADOOP_HOME"] = r"C:\hadoop"
os.environ["hadoop.home.dir"] = r"C:\hadoop"
from pyspark.sql.functions import (
    col,
    sum,
    avg,
    max,
    min,
    count,
    when,
    round,
    to_date,
    max_by,
    min_by
)

from pyspark.sql.types import (
    StructType,
    StructField,
    IntegerType,
    StringType,
    DoubleType
)

# -----------------------------------
# Operation 1 : Create Spark Session
# -----------------------------------

spark = (
    SparkSession.builder
    .appName("EnterpriseEmployeeAnalytics")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

print("Spark started successfully")

# -----------------------------------
# Operation 2 : Read Employee CSV
# -----------------------------------

schema = StructType([
    StructField("employee_id", IntegerType(), True),
    StructField("employee_name", StringType(), True),
    StructField("gender", StringType(), True),
    StructField("age", IntegerType(), True),
    StructField("department", StringType(), True),
    StructField("designation", StringType(), True),
    StructField("city", StringType(), True),
    StructField("salary", IntegerType(), True),
    StructField("experience", IntegerType(), True),
    StructField("joining_date", StringType(), True),
    StructField("performance_rating", DoubleType(), True),
    StructField("employment_status", StringType(), True)
])

employee_df = spark.read.csv(
    "data/employee_enterprise.csv",
    header=True,
    schema=schema,
    mode="FAILFAST"
)

employee_df = employee_df.withColumn(
    "joining_date",
    to_date(col("joining_date"), "yyyy-MM-dd")
)

# -----------------------------------
# Operation 3 : Display Schema
# -----------------------------------

print("\nOperation 3 : Employee Schema")

employee_df.printSchema()

# -----------------------------------
# Operation 4 : First 10 Employees
# -----------------------------------

print("\nOperation 4 : First 10 Employees")

employee_df.show(10, truncate=False)

# -----------------------------------
# Operation 5 : Employee Count
# -----------------------------------

print("\nOperation 5 : Employee Count")

print(employee_df.count())

# -----------------------------------
# Operation 6 : Employee Details
# -----------------------------------

print("\nOperation 6 : Employee Details")

employee_df.select(
    "employee_name",
    "department",
    "salary"
).show()

# -----------------------------------
# Operation 7 : IT Employees
# -----------------------------------

print("\nOperation 7 : IT Employees")

employee_df.filter(
    col("department") == "IT"
).show()

# -----------------------------------
# Operation 8 : Salary > 80000
# -----------------------------------

print("\nOperation 8 : Employees Salary > 80000")

employee_df.filter(
    col("salary") > 80000
).show()

# -----------------------------------
# Operation 9 : Experience > 5
# -----------------------------------

print("\nOperation 9 : Experience > 5")

employee_df.filter(
    col("experience") > 5
).show()

# -----------------------------------
# Operation 10 : Annual Salary
# -----------------------------------

print("\nOperation 10 : Annual Salary")

employee_df = employee_df.withColumn(
    "annual_salary",
    col("salary") * 12
)

employee_df.select(
    "employee_name",
    "salary",
    "annual_salary"
).show()

# -----------------------------------
# Operation 11 : Bonus Calculation
# -----------------------------------

print("\nOperation 11 : Bonus Calculation")

employee_df = employee_df.withColumn(
    "bonus",
    when(
        col("salary") > 80000,
        col("salary") * 0.15
    ).when(
        col("salary") >= 65000,
        col("salary") * 0.10
    ).otherwise(
        col("salary") * 0.05
    )
)

employee_df.select(
    "employee_name",
    "salary",
    "bonus"
).show()

# -----------------------------------
# Operation 12 : Salary Grade
# -----------------------------------

print("\nOperation 12 : Salary Grade")

employee_df = employee_df.withColumn(
    "salary_grade",
    when(col("salary") > 100000, "A")
    .when(col("salary") >= 80000, "B")
    .when(col("salary") >= 60000, "C")
    .otherwise("D")
)

employee_df.select(
    "employee_name",
    "salary",
    "salary_grade"
).show()

# -----------------------------------
# Operation 13 : Salary Descending
# -----------------------------------

print("\nOperation 13 : Salary Descending")

employee_df.orderBy(
    col("salary").desc()
).show()

# -----------------------------------
# Operation 14 : Experience Ascending
# -----------------------------------

print("\nOperation 14 : Experience Ascending")

employee_df.orderBy(
    col("experience").asc()
).show()

# -----------------------------------
# Operation 15 : Salary Statistics
# -----------------------------------

print("\nOperation 15 : Salary Statistics")

employee_df.agg(
    max("salary").alias("max_salary"),
    min("salary").alias("min_salary"),
    round(avg("salary"), 2).alias("average_salary"),
    sum("salary").alias("total_salary")
).show()

# -----------------------------------
# Operation 16 : Department Wise Count
# -----------------------------------

print("\nOperation 16 : Department Wise Count")

employee_df.groupBy(
    "department"
).agg(
    count("employee_id").alias("employee_count")
).orderBy(
    "department"
).show()

# -----------------------------------
# Operation 17 : Department Wise Avg Salary
# -----------------------------------

print("\nOperation 17 : Department Wise Average Salary")

employee_df.groupBy(
    "department"
).agg(
    round(avg("salary"), 2).alias("average_salary")
).orderBy(
    "department"
).show()

# -----------------------------------
# Operation 18 : Department Wise Max Salary
# -----------------------------------

print("\nOperation 18 : Department Wise Max Salary")

employee_df.groupBy(
    "department"
).agg(
    max("salary").alias("max_salary")
).orderBy(
    "department"
).show()

# -----------------------------------
# Operation 19 : Highest Paid Employee
# -----------------------------------

print("\nOperation 19 : Highest Paid Employee By Department")

highest_paid_df = employee_df.groupBy(
    "department"
).agg(
    max_by("employee_id", "salary").alias("employee_id"),
    max_by("employee_name", "salary").alias("employee_name"),
    max("salary").alias("salary")
)

highest_paid_df.orderBy(
    "department"
).show()

# -----------------------------------
# Operation 20 : Lowest Paid Employee
# -----------------------------------

print("\nOperation 20 : Lowest Paid Employee By Department")

lowest_paid_df = employee_df.groupBy(
    "department"
).agg(
    min_by("employee_id", "salary").alias("employee_id"),
    min_by("employee_name", "salary").alias("employee_name"),
    min("salary").alias("salary")
)

lowest_paid_df.orderBy(
    "department"
).show()

# -----------------------------------
# Operation 21 : High Performers
# -----------------------------------

print("\nOperation 21 : High Performing Employees")

employee_df.filter(
    (col("performance_rating") > 4)
    & (col("experience") > 5)
    & (col("salary") > 70000)
).show()

# -----------------------------------
# Operation 22 : Export CSV
# -----------------------------------

print("\nOperation 22 : Exporting CSV")

# employee_df.write \
#     .mode("overwrite") \
#     .option("header", True) \
#     .csv("output/transformed_employees")

# print("Employee data exported successfully")
employee_df.toPandas().to_csv(
    "output/transformed_employees.csv",
    index=False
)

print("Employee data exported successfully")

# -----------------------------------
# Stop Spark
# -----------------------------------

spark.stop()

print("Spark Session Stopped Successfully")