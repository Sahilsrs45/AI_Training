import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("customer_orders.csv")

print("\n========== ORIGINAL DATA ==========")
print(df)

original_count = len(df)


email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

# Duplicate Order IDs
duplicate_orders = df[df.duplicated(subset=["Order_ID"], keep=False)]

# Invalid Emails
invalid_emails = df[
    ~df["Email"].astype(str).str.match(email_pattern, na=False)
]

# Invalid Dates
invalid_dates = df[
    pd.to_datetime(df["Order_Date"], errors="coerce").isnull()
]

# Null Product Category
null_category = df[
    df["Product_Category"].isnull()| (df["Product_Category"].astype(str).str.strip() == "")
    | (df["Product_Category"].astype(str).str.strip() == "-")]

# Negative Quantity
quantity_numeric = pd.to_numeric(df["Quantity"], errors="coerce")

negative_quantity = df[quantity_numeric < 0]

# Invalid Unit Price
price_numeric = pd.to_numeric(df["Unit_Price"], errors="coerce")

invalid_price = df[price_numeric.isnull()| (price_numeric <= 0)]

# Missing State
missing_state = df[df["State"].isnull() | (df["State"].astype(str).str.strip() == "")]
# Name Length > 30
long_name = df[df["Customer_Name"].astype(str).str.len() > 30]

# PRINT REJECTED RECORDS
rejected_df = pd.concat([
    duplicate_orders,
    invalid_emails,
    invalid_dates,
    null_category,
    negative_quantity,
    invalid_price,
    missing_state,
    long_name]).drop_duplicates()

print("\n========== REJECTED RECORDS ==========")
print(rejected_df)

# Save Rejected File
rejected_df.to_csv("rejects.csv", index=False)

print("\nReject file created successfully.")

# DATA CLEANSING

clean_df = df.copy()

# Remove duplicate Order IDs
clean_df = clean_df.drop_duplicates(subset=["Order_ID"])

# Convert Quantity and Unit Price to Numeric
clean_df["Quantity"] = pd.to_numeric(clean_df["Quantity"],errors="coerce")

clean_df["Unit_Price"] = pd.to_numeric(clean_df["Unit_Price"],errors="coerce")

# Remove Invalid Emails
clean_df = clean_df[clean_df["Email"].astype(str).str.match(email_pattern,na=False)]

# Remove Invalid Dates
clean_df["Order_Date"] = pd.to_datetime(clean_df["Order_Date"],errors="coerce")

clean_df = clean_df[clean_df["Order_Date"].notnull()]

# Remove Null Category
clean_df = clean_df[clean_df["Product_Category"].notnull()]

clean_df = clean_df[clean_df["Product_Category"].astype(str).str.strip() != ""]

clean_df = clean_df[clean_df["Product_Category"].astype(str).str.strip() != "-"]

# Remove Negative Quantity
clean_df = clean_df[clean_df["Quantity"] >= 0]

# Remove Invalid Price
clean_df = clean_df[clean_df["Unit_Price"] > 0]

# Remove Missing State
clean_df = clean_df[clean_df["State"].notnull()]

clean_df = clean_df[clean_df["State"].astype(str).str.strip() != ""]

# Remove Long Names
clean_df = clean_df[clean_df["Customer_Name"].astype(str).str.len() <= 30]

print("\n========== CLEAN DATA ==========")
print(clean_df)

#DATA TRANSFORMATION
clean_df["Order_Amount"] = (clean_df["Quantity"]* clean_df["Unit_Price"])

segment = []

for amount in clean_df["Order_Amount"]:

    if amount >= 50000:
        segment.append("Premium")

    elif amount >= 20000:
        segment.append("Gold")

    elif amount >= 5000:
        segment.append("Silver")

    else:
        segment.append("Standard")

clean_df["Customer_Segment"] = segment

print("\n========== TRANSFORMED DATA ==========")
clean_df.to_csv("customer_orders_clean.csv",index=False)

engine = create_engine(
    "mysql+pymysql://root:root@localhost/customer_order_db")

with engine.connect() as conn:

    conn.exec_driver_sql("""

    CREATE TABLE IF NOT EXISTS customer_orders(

    order_id VARCHAR(15) PRIMARY KEY,

    customer_id VARCHAR(15) NOT NULL,

    customer_name VARCHAR(30) NOT NULL,

    email VARCHAR(100) NOT NULL,

    order_date DATE NOT NULL,

    product_category VARCHAR(30) NOT NULL,

    quantity INT,

    unit_price DECIMAL(10,2),

    state VARCHAR(30),

    order_amount DECIMAL(12,2),

    customer_segment VARCHAR(20)

    )

    """)

clean_df.to_sql(
    "customer_orders",
    con=engine,
    if_exists="append",
    index=False
)

print("Data transfered to db successfully")