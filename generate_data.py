import pandas as pd
import numpy as np

np.random.seed(42)

n = 2000

data = {
    "Age": np.random.randint(21, 60, n),
    "Salary": np.random.randint(20000, 100000, n),
    "Department": np.random.choice(
        ["IT", "HR", "Sales", "Finance", "Marketing"], n
    ),
    "Job_Satisfaction": np.random.randint(1, 6, n),
    "Years_At_Company": np.random.randint(1, 31, n)
}

df = pd.DataFrame(data)

# Calculate synthetic attrition risk
# Calculate synthetic attrition risk
risk = (
    0.50 * (5 - df["Job_Satisfaction"]) / 4
    + 0.25 * (100000 - df["Salary"]) / 80000
    + 0.25 * (30 - df["Years_At_Company"]) / 29
)

# Assign attrition based on risk score
df["Attrition"] = np.where(
    risk >= 0.50,
    "Yes",
    "No"
)
print("New Employee Dataset Created!")
print("Total Employees:", len(df))

print("\nAttrition Count:")
print(df["Attrition"].value_counts())

df.to_csv("employee_data.csv", index=False)

print("\nDataset saved successfully!")