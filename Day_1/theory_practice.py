# #Profile name variables

# your_name = "Vinay"
# current_role = "SAP BW Consultant"
# experience_years = 2.5
# current_salary = 700000.0
# target_salary = 1200000.0
# is_learning_python = True

# # List of tools and technologies you are learning
# tools_learning = ["Python", "SQL", "Spark", "Hadoop", "AWS"]

# # Disctionary - learning plan
# learning_plan = {
#     "month_1": "Python basics + SQL fundamentals + Azure Basics",
#     "month_2": "Spark + Databricks + DBT + Airflow",
#     "month_3": "Projects + Interview preparation + Applying for jobs",
#     "daily_time_commitment": "2-3 hours",
#     "goal" : "To land a Cloud Data Engineer role in 3 months"
# }

# # Print the profile summary

# print(f"="*50)
# print(f"Name: {your_name}")
# print(f"Current Role : {current_role}")
# print(f"Experience (years): {experience_years}")
# print(f"Current Salary: {current_salary}")
# print(f"Target Salary: {target_salary}")
# print(f"Learning Python: {is_learning_python}")
# print(f"Learning Tools: " + ", ".join(tools_learning))

# print(f"Learning Tools: {'- '.join(tools_learning)}")

# print(f"Learning Plan:")
# for month, plan in learning_plan.items():
#     print(f"{month} : {plan}")

# print(f"="*50)

# print(type(learning_plan))
# print(type(tools_learning))

# # Loops & Conditions

# data_files = [
#     {"name" : "sales_q1.csv", "rows":50000, "status":"ready"},
#     {"name" : "sales_q2.csv", "rows":0, "status":"empty"},
#     {"name" : "sales_q3.csv", "rows":1200000, "status":"ready"},
#     {"name" : "sales_q4.csv", "rows":500, "status":"ready"},
# ]

# print(type(data_files))

# print("/n"+"="*50)

# print("FILE VALIDATION REPORT")
# print("="*50)

# for file in data_files:
#     name = file["name"]
#     rows = file["rows"]
#     status = file["status"]

#     if rows == 0:
#         action = "SKIP - empty file"
#     elif rows < 10000:
#         action = "DIRECT LOAD - small file"
#     elif rows > 10000:
#         action = "DIRECT LOAD - large file"
#     else: 
#         action = "SPARK LOAD - large file"

#     print(f"{name} | Rows: {rows} | Action: {action}")


new_dict = {"Emp":"Vinay","Age":25,"Time":2}

print(new_dict)
print(new_dict.get("Emp"))
print(new_dict["Age"])