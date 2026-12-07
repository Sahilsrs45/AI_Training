from pyspark.sql import SparkSession
import pandas
from pyspark.sql.functions import(
    col,
    max_by,
    min_by,
    sum,
    avg,
    max,
    min,
    count,
    round,
    desc,
    asc,
    when
)
 
from pyspark.sql.types import(
    StructType,
    StructField,
    IntegerType,
    StringType,
    DoubleType
)
 
from pyspark.sql.window import Window
 
#Create spark session
spark = (
    SparkSession.builder
    .appName("main")
    .master("local[*]")
    .getOrCreate()
)
print("Spark started successfully")
 
schema = StructType([
    StructField("employee_id",IntegerType(),True),
    StructField("employee_name",StringType(),True),
    StructField("gender",StringType(),True),
    StructField("department",StringType(),True),
    StructField("city",StringType(),True),
    StructField("salary",DoubleType(),True),
    StructField("experience",IntegerType(),True),
    StructField("performance_rating",IntegerType(),True),
])
 
employee_df = spark.read.csv(
    "data/employee_enterprise.csv",
    header = True,
    schema = schema,
    mode = "FAILFAST"  
)
 
employee_df.show()
 
employee_df.printSchema()
 
print("Total Employees:")
print(employee_df.count())
 
print("Employee Name, Department and Salary:")
 
employee_df.select(
    "employee_name",
    "department",
    "salary"
).show()
 
print("Employees in IT Department:")
 
employee_df.filter(
    col("department") == "IT"
).show()
 
print("Employees earning more than 80000:")
 
employee_df.filter(
    col("salary") > 80000
).show()
 
print("Employees with experience greater than 5 years:")
 
employee_df.filter(
    col("experience") > 5
).show()
 
print("Adding Annual Salary Column:")
 
employee_df = employee_df.withColumn(
    "annual_salary",
    col("salary") * 12
)
 
employee_df.show()
 
# Bonus Column
 
employee_df = employee_df.withColumn(
    "bonus",
    when(col("salary") > 80000, col("salary") * 0.15)
    .when(
        (col("salary") >= 60000) & (col("salary") <= 80000),
        col("salary") * 0.10
    )
    .otherwise(col("salary") * 0.05)
)
 
employee_df.select(
    "employee_name",
    "salary",
    "bonus"
).show()
 
 
#Salary Grade
employee_df = employee_df.withColumn(
    "salary_grade",
    when(col("salary") > 100000, "A")
    .when(
        (col("salary") >= 80000) & (col("salary") <= 100000),
        "B"
    )
    .when(
        (col("salary") >= 60000) & (col("salary") < 80000),
        "C"
    )
    .otherwise("D")
)
 
employee_df.select(
    "employee_name",
    "salary",
    "salary_grade"
).show()
 
 
print("Employees Sorted by Salary (Descending)")
 
employee_df.orderBy(
    col("salary").desc()
).show()
 
 
print("Employees Sorted by Experience (Ascending)")
 
employee_df.orderBy(
    col("experience").asc()
).show()
 
employee_df.agg(
    max("salary").alias("Maximum Salary"),
    min("salary").alias("Minimum Salary"),
    round(avg("salary"), 2).alias("Average Salary"),
    sum("salary").alias("Total Salary")
).show()
 
 
employee_df.groupBy("department").agg(
   count("salary")
).show()
 
employee_df.groupBy("department").agg(
    avg("salary")
).show()
 
 
employee_df.groupBy("department").agg(
    max("salary").alias("highest_salary"),
    max_by("employee_name", "salary").alias("employee_name")
).show()
 
employee_df.filter(
    (col("performance_rating") > 4) &
    (col("experience") > 5) &
    (col("salary") > 70000)
).show()