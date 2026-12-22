import pandas as pd

df = pd.read_csv("employee_data.csv")

print("EMPLOYEE DATA ANALYSIS")
print("----------------------")

# Statistical information
print("\nStatistical Summary:")
print(df.describe())

# Attrition count
print("\nAttrition Count:")
print(df["Attrition"].value_counts())

# Average salary
print("\nAverage Salary:")
print(df["Salary"].mean())

# Average age
print("\nAverage Age:")
print(df["Age"].mean())

# Department-wise employee count
print("\nDepartment-wise Employees:")
print(df["Department"].value_counts())

# Average job satisfaction
print("\nAverage Job Satisfaction:")
print(df["Job_Satisfaction"].mean())