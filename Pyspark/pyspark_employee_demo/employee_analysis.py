from pyspark.sql import SparkSession

import os
import sys
from pyspark.sql.functions import col,when

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
spark=(
    SparkSession.builder
    .appName("Employee Analysis")
    .master("local[*]")
    .getOrCreate()
)

# print("Spark application started successfully")
# spark.stop()


employee_data=[
    (101,"Shreyansh","IT",50000,"Noida"),
    (102,"Prince","HR",40000,"Delhi"),
    (103,"Hitesh","Finance",45000,"Gurugram"),
    (104,"Sahil","IT",50000,"Pune"),
    (105,"Pranjali","Sales",50000,"Delhi"),
    (106,"Akash","IT",88000,"Noida"),
    (107,"Shivranjan","HR",55000,"Mumbai"),
    
    
    ]
columns=["employee_id",
         "employee_name",
         "department",
         "salary",
         "city"]

employee_df=spark.createDataFrame(employee_data,
                                  columns)

# #showall data
# employee_df.show()
# employee_df.select(
#     "employee_name",
#     "department",
#     "salary"
# ).show()


# # 1st 3 records
# employee_df.show(3)

# #display without cutting long values
# employee_df.show(truncate=False)

# #get first row
# first_employee=employee_df.first()
# print(first_employee)
# employee_df.show(1)


# #Another way using limit
# employee_df.limit(1).show()

# #Access individual column values
# print(first_employee["employee_name"])
# print(first_employee[""])

# #column wise filter

# employee_df.select(
#     col("employee_name"),
#     col("salary")
# ).show()

# employee_df.filter(
#     col("department")=="IT"
#     ).show()
# #or
# #employee_df.where()


# employee_df.filter(
#     col("salary")>45000
# ).show()



# employee_df.filter(
#      (col("deprtment")=="IT") & (col("salary")>50000)
#   ).show()

# employee_df.filter(
#     ((col("department")=="IT") | (col("department")=="Finance")
#     & (col("city")=="Noida") | (col("city")=="Pune"))
# ).show()




# #add new column
# employee_df=employee_df.withColumn(
#     "annual_salary",col("salary")*12
# )

# employee_df.show()


#add bonus
employee_df=employee_df.withColumn(
    
    "bonus", col("salary")*0.10
)
employee_df.show()



#when condition 
employee_df=employee_df.withColumn(
    "salary_category",
    when(col("salary")>=50000,"High")
    .otherwise("Standard")
)

spark.stop()