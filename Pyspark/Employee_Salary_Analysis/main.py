from pyspark.sql import SparkSession
Spark=(SparkSession.builder
       .appName("Employee_Salary_Ananlysis"))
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
    min_by,
    desc
)

from pyspark.sql.types import (
    StructType,
    StructField,
    IntegerType,
    StringType,
    DoubleType
)

spark = (
    SparkSession.builder
    .appName("EnterpriseEmployeeAnalytics")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

print("Spark started successfully")


#Read csv

schema = StructType([
    StructField("Employee_ID", IntegerType(), True),
    StructField("Employee_Name", StringType(), True),
    StructField("Department", StringType(), True),
    StructField("City", StringType(), True),
    StructField("Salary", IntegerType(), True),
    StructField("Experience", IntegerType(), True),
])

employee_df = spark.read.csv(
    "data/employees.csv",
    header=True,
    schema=schema,
    mode="FAILFAST"
)
# Operation 3 : Display Schema
# -----------------------------------

print("\nOperation 3 : Employee Schema")

employee_df.printSchema()

#3
employee_df.show()

#4 Find employees working in the IT department.  
it_emp_df = employee_df.filter(col("Department") == "IT")
it_emp_df.show()
#5 Find employees whose salary is greater than ₹50,000.  
salary_greater=employee_df.filter(col("Salary")>50000)
salary_greater.show()
#6 Calculate the average salary of all employees.  
avg_sal=employee_df.agg(round(avg("Salary"),2).alias("avg_sal"))
avg_sal.show()

#7 Find the highest-paid employee.  
highest_sal=employee_df.agg(max("Salary").alias("max_sal"))
highest_sal.show()

#8Count employees department-wise.  
count_emp=employee_df.groupBy("department").agg(count("Employee_ID"))
count_emp.show()

#9 Sort employees by salary in descending order.  
sal_order = employee_df.orderBy("Salary", ascending=False)
sal_order.show()
#10 Save the filtered IT employee data into a new CSV file. 

it_emp_df.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/it_employees")
