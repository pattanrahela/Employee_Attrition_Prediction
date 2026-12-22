import streamlit as st
import pandas as pd
import joblib

# Load trained model and dataset
model = joblib.load("attrition_model.pkl")
df = pd.read_csv("employee_data.csv")

# Page settings
st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="👨‍💼",
    layout="wide"
)

# Dashboard title
st.title("👨‍💼 Employee Attrition Prediction System")
st.write("Analyze employee data and predict employee attrition.")

st.divider()

# Employee statistics
st.subheader("📊 Employee Overview")

col1, col2, col3 = st.columns(3)

total = len(df)
left = (df["Attrition"] == "Yes").sum()
stayed = (df["Attrition"] == "No").sum()

col1.metric("Total Employees", total)
col2.metric("Employees Left", left)
col3.metric("Employees Stayed", stayed)

st.divider()

# Charts
st.subheader("📈 Attrition Analysis")

attrition_count = df["Attrition"].value_counts()
st.bar_chart(attrition_count)

st.subheader("Department-wise Employees")
department_count = df["Department"].value_counts()
st.bar_chart(department_count)

st.divider()

# Prediction section
st.subheader("🔮 Predict Employee Attrition")

age = st.number_input("Employee Age", min_value=18, max_value=100, value=25)
salary = st.number_input("Monthly Salary", min_value=0, value=35000)
department = st.selectbox(
    "Department",
    ["IT", "HR", "Sales", "Finance", "Marketing"]
)
satisfaction = st.slider(
    "Job Satisfaction",
    min_value=1,
    max_value=5,
    value=3
)
years = st.number_input(
    "Years at Company",
    min_value=0,
    max_value=50,
    value=3
)

if st.button("Predict Attrition"):
    employee = pd.DataFrame([{
        "Age": age,
        "Salary": salary,
        "Department": department,
        "Job_Satisfaction": satisfaction,
        "Years_At_Company": years
    }])

    prediction = model.predict(employee)[0]

    if prediction == "Yes":
        st.error("Employee may leave the company.")
    else:
        st.success("Employee may stay in the company.")