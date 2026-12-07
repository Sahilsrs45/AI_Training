import pandas as pd
from sqlalchemy import create_engine

# ==========================
# READ CSV FILES
# ==========================

employee = pd.read_csv("data/employees.csv")
department = pd.read_csv("data/departments.csv")

print(employee.head(3))
print(department.head(3))

# ==========================
# CLEANING & VALIDATION
# ==========================

# Missing Values
print("\nMissing Values:")
print(employee.isnull().sum())

# Duplicate Records Count
print("\nDuplicate Records:")
print(employee.duplicated().sum())

# Duplicate Columns
duplicate_columns = employee.columns[employee.columns.duplicated()]

print("\nDuplicate Columns:")
print(duplicate_columns)

# Display Duplicate Rows
duplicate_rows = employee[employee.duplicated()]

print("\nDuplicate Rows:")
print(duplicate_rows)

# Number of Duplicate Rows
print("\nNumber of Duplicate Rows:")
print(employee.duplicated().sum())

# Remove Duplicates
employee = employee.drop_duplicates()

# Fill Missing Values
employee["name"] = employee["name"].fillna("Unknown")

employee["department"] = employee["department"].fillna("Not Assigned")

employee["salary"] = employee["salary"].fillna(employee["salary"].mean())

# ==========================
# TRANSFORMATION
# ==========================

# Merge Employee and Department Data
merged_df = pd.merge(
    employee,
    department,
    on="department",
    how="left"
)

# Bonus Calculation
merged_df["bonus"] = merged_df["salary"] * 0.10

# Annual Salary Calculation
merged_df["annual_salary"] = merged_df["salary"] * 12

# Salary Category
def category(salary):
    if salary >= 55000:
        return "High"
    else:
        return "Normal"

merged_df["salary_category"] = merged_df["salary"].apply(category)

print("\nTransformed Data:")
print(merged_df.head())

# ==========================
# LOAD TO CSV
# ==========================

merged_df.to_csv(
    "data/cleaned_employee_data.csv",
    index=False
)

print("\nCleaned CSV Saved Successfully")

# ==========================
# LOAD TO MYSQL
# ==========================

engine = create_engine(
    "mysql+pymysql://root:root@localhost/company_db"
)

print(engine)
merged_df.to_sql(
    "employee_master",
    con=engine,
    if_exists="replace",
    index=False
)

print("\nData Loaded to MySQL Successfully")