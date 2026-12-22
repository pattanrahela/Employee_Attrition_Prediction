import pandas as pd
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("employee_data.csv")

# Count employees by attrition
attrition_count = df["Attrition"].value_counts()

# Create bar chart
plt.figure(figsize=(7, 5))

plt.bar(attrition_count.index, attrition_count.values)

plt.title("Employee Attrition Analysis")
plt.xlabel("Attrition Status")
plt.ylabel("Number of Employees")
plt.show()

# Second graph: Attrition by Department
department_attrition = df.groupby(
    ["Department", "Attrition"]
).size().unstack()

department_attrition.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Employee Attrition by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=45)
plt.legend(title="Attrition")

plt.tight_layout()
plt.show()
