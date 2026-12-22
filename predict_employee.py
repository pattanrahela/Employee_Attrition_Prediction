import pandas as pd
import joblib

# Load the trained model
model = joblib.load("attrition_model.pkl")

print("==============================")
print(" EMPLOYEE ATTRITION PREDICTION")
print("==============================")

age = int(input("Enter employee age: "))
salary = int(input("Enter monthly salary: "))
department = input("Enter department (IT, HR, Sales, Finance, Marketing): ")
satisfaction = int(input("Enter job satisfaction (1-5): "))
years = int(input("Enter years at company: "))

# Create employee data
employee = pd.DataFrame([{
    "Age": age,
    "Salary": salary,
    "Department": department,
    "Job_Satisfaction": satisfaction,
    "Years_At_Company": years
}])

# Make prediction
prediction = model.predict(employee)[0]

print("\nPrediction Result:")

if prediction == "Yes":
    print("Employee may leave the company.")
else:
    print("Employee may stay in the company.")