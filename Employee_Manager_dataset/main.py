import pandas as pd

# Manager DataFrame
manager_df = pd.DataFrame({
    "manager_id": ["M001","M002","M003","M004","M005","M006","M007","M008","M009","M010",
                   "M011","M012","M013","M014","M015","M016","M017","M018","M019","M020"],
    "manager_name": ["Amit Sharma","Priya Nair","Rahul Mehta","Neha Kapoor","Vikram Singh",
                     "Anjali Rao","Karan Shah","Sneha Iyer","Rohit Verma","Pooja Gupta",
                     "Arjun Patel","Meera Joshi","Nikhil Das","Ritu Malhotra","Sanjay Kulkarni",
                     "Kavita Menon","Dev Bansal","Isha Sethi","Manish Yadav","Tanya Bose"],
    "department": ["IT","HR","Finance","Sales","Operations",
                   "IT","HR","Finance","Sales","Operations",
                   "IT","HR","Finance","Sales","Operations",
                   "IT","HR","Finance","Sales","Operations"],
    "city": ["Pune","Bengaluru","Kolkata","Mumbai","Hyderabad",
             "Jaipur","Delhi","Chennai","Pune","Bengaluru",
             "Kolkata","Mumbai","Hyderabad","Jaipur","Delhi",
             "Chennai","Pune","Bengaluru","Kolkata","Mumbai"],
    "salary_inr": [85000,88500,92000,95500,99000,
                   102500,106000,109500,113000,116500,
                   120000,123500,127000,130500,134000,
                   137500,141000,144500,148000,151500]
})

# Employee DataFrame
employee_df = pd.DataFrame({
    "emp_id": ["E001","E002","E003","E004","E005","E006","E007","E008","E009","E010",
               "E011","E012","E013","E014","E015","E016","E017","E018","E019","E020"],
    "employee_name": ["Aarav Kumar","Diya Shah","Aditya Jain","Sara Khan","Rohan Gupta",
                      "Ananya Das","Kabir Sinha","Ishita Rao","Varun Nair","Simran Kaur",
                      "Yash Patel","Nisha Verma","Harsh Mehta","Tara Kapoor","Om Prakash",
                      "Riya Sen","Akash Singh","Maya Iyer","Sahil Bansal","Pallavi Joshi"],
    "department": ["IT","Finance","Operations","HR","Sales",
                   "IT","Finance","Operations","HR","Sales",
                   "IT","Finance","Operations","HR","Sales",
                   "IT","Finance","Operations","HR","Sales"],
    "city": ["Delhi","Jaipur","Hyderabad","Mumbai","Kolkata",
             "Bengaluru","Pune","Chennai","Delhi","Jaipur",
             "Hyderabad","Mumbai","Kolkata","Bengaluru","Pune",
             "Chennai","Delhi","Jaipur","Hyderabad","Mumbai"],
    "manager_id": ["M001","M008","M015","M002","M009",
                   "M016","M003","M010","M017","M004",
                   "M011","M018","M005","M012","M019",
                   "M006","M013","M020","M007","M014"],
    "salary_inr": [32000,33750,35500,37250,39000,
                   40750,42500,44250,46000,47750,
                   49500,51250,53000,54750,56500,
                   58250,60000,61750,63500,65250]
})

print(manager_df.head())
print()
print(employee_df.head())


#Find maximum salary from department = IT
max_sal=employee_df[employee_df["department"]=="IT"]["salary_inr"].max()
print(max_sal)
#Find average salary for all departments
avg_sal=employee_df.groupby("department")["salary_inr"].mean()
print(avg_sal)
#Display managers with salary more than the department average
dept_avg = manager_df.groupby(
    "department",
    as_index=False
)["salary_inr"].mean().rename(
    columns={"salary_inr": "dept_avg_salary"}
)

merged_df = pd.merge(
    manager_df,
    dept_avg,
    on="department"
)

result = merged_df[
    merged_df["salary_inr"] > merged_df["dept_avg_salary"]
]

print(result)
#Display "Emp id, emp name, manager id, manager name" by joining/merging the 2 datasets.
merged_df1=pd.merge(employee_df,manager_df,
                    on="manager_id")
print(merged_df1[["emp_id","employee_name","manager_id","manager_name"]])

#Find the manager who has the maximum number of employees reporting to them.
emp_count=employee_df.groupby("manager_id")["emp_id"].count().sort_values(ascending=False)
print(emp_count)
#Find manager who does not have any employee reporting to them.
managers_without_emp = manager_df[
    ~manager_df["manager_id"].isin(employee_df["manager_id"])
]

print(managers_without_emp)

#Find out the count of employees + managers from each department.
emp_count = employee_df.groupby("department")["emp_id"].count()

mgr_count = manager_df.groupby("department")["manager_id"].count()

total_count = emp_count + mgr_count

print(total_count)
#Find out the department which has the maximum aggregate salary.
avg_salary_emp=employee_df.groupby("department")["salary_inr"].sum()
avg_salary_mngr=manager_df.groupby("department")["salary_inr"].sum()

total_avg=avg_salary_emp+avg_salary_mngr
print(total_avg.idxmax())
#Find out employees who report to manager in a different city. (employee's city not equal to manager's city)
#Find out employees who report to the same manager.