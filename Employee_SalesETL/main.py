import pandas as pd

# ==========================================
# READ CSV
# ==========================================

employee_df = pd.read_csv("data/Employee_Sales.csv")

print("================================================")
print("Original Dataset")
print(employee_df)
print("================================================")

# ==========================================
# TOTAL RECORDS
# ==========================================

print("Total Records :", len(employee_df))
print("================================================")

# ==========================================
# CLEANING
# ==========================================

for col in employee_df.select_dtypes(include="object"):
    employee_df[col] = employee_df[col].str.strip()

employee_df = employee_df.replace("", pd.NA)

print("After Cleaning")
print(employee_df)

print("================================================")

# ==========================================
# DATASET INFORMATION
# ==========================================

print("Shape :", employee_df.shape)

print("================================================")

print("Dataset Information")
employee_df.info()

print("================================================")

print("Description")
print(employee_df.describe(include="all"))

print("================================================")

# ==========================================
# MISSING VALUES
# ==========================================

print("Missing Values")
print(employee_df.isnull().sum())

print("================================================")

print("Missing Values using isna()")
print(employee_df.isna().sum())

print("================================================")

# ==========================================
# DUPLICATES
# ==========================================

print("Duplicate Employee IDs")

df_duplicate = employee_df[
    employee_df.duplicated(subset="Emp_ID", keep=False)
]

print(df_duplicate)

print("================================================")

# ==========================================
# NULL EMPLOYEE IDS
# ==========================================

print("Employees with Null Emp_ID")

null_emp_id = employee_df[
    employee_df["Emp_ID"].isna()
]

print(null_emp_id)

print("================================================")

# ==========================================
# JOINING DATE VALIDATION
# ==========================================

print("Invalid Joining Dates")

invalid_dates = employee_df[
    pd.to_datetime(
        employee_df["Joining_Date"],
        errors="coerce"
    ).isna()
]

print(invalid_dates)

print("================================================")

print("Convert Joining_Date to Datetime")

employee_df["Joining_Date"] = pd.to_datetime(
    employee_df["Joining_Date"],
    errors="coerce"
)

employee_df["Joining_Date"] = employee_df[
    "Joining_Date"
].fillna(
    pd.Timestamp.today().normalize()
)

print(employee_df[["Emp_ID", "Joining_Date"]])

print("================================================")

# ==========================================
# SALARY VALIDATION
# ==========================================

print("Convert Salary to Numeric")

employee_df["Salary"] = pd.to_numeric(
    employee_df["Salary"],
    errors="coerce"
)

print("================================================")

print("Negative Salary Records")

negative_salary = employee_df[
    employee_df["Salary"] < 0
]

print(negative_salary)

print("================================================")

print("Fix Negative Salary")

employee_df["Salary"] = employee_df["Salary"].abs()

print(employee_df["Salary"])

print("================================================")

print("Replace Null Salary with 0")

employee_df["Salary"] = employee_df[
    "Salary"
].fillna(0)

print(employee_df["Salary"])

print("================================================")

# ==========================================
# NAME VALIDATION
# ==========================================

print("Names having length >= 30")

long_names = employee_df[
    employee_df["Name"].str.len() >= 30
]

print(long_names)

print("================================================")

print("Fix Long Names")

employee_df.loc[
    employee_df["Name"].str.len() >= 30,
    "Name"
] = "Sahil Ranawade"

print(employee_df["Name"])

print("================================================")

# ==========================================
# MONTHLY SALES VALIDATION
# ==========================================

print("Convert Monthly Sales to Numeric")

employee_df["Monthly_Sales"] = pd.to_numeric(
    employee_df["Monthly_Sales"],
    errors="coerce"
)

employee_df["Monthly_Sales"] = employee_df[
    "Monthly_Sales"
].fillna(0)

print(employee_df["Monthly_Sales"])

print("================================================")

# ==========================================
# DERIVED COLUMN
# ==========================================

print("Sales Category")

def derive_column(monthly_sales):

    if monthly_sales >= 120000:
        return "Platinum"

    elif monthly_sales >= 100000:
        return "Gold"

    elif monthly_sales >= 80000:
        return "Silver"

    else:
        return "Bronze"


employee_df["Sales_Category"] = employee_df[
    "Monthly_Sales"
].apply(derive_column)

print(
    employee_df[
        [
            "Emp_ID",
            "Name",
            "Monthly_Sales",
            "Sales_Category"
        ]
    ]
)

print("================================================")

# ==========================================
# FINAL CLEANED DATASET
# ==========================================

print("Final Cleaned Dataset")

print(employee_df)

print("================================================")

# ==========================================
# SAVE CLEANED DATA
# ==========================================

employee_df.to_csv(
    "data/Employee_Sales_Cleaned.csv",
    index=False
)

print("Cleaned CSV Saved Successfully")

print("================================================")