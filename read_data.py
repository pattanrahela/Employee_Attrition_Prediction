import pandas as pd

# Load employee dataset
df = pd.read_csv("employee_data.csv")

print("Dataset Loaded Successfully!")

# Display first 10 records
print("\nFirst 10 Employees:")
print(df.head(10))

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())