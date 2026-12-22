
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load employee dataset
df = pd.read_csv("employee_data.csv")
# Check missing values
print("Missing values before cleaning:")
print(df.isnull().sum())

# Remove missing values
df.dropna(inplace=True)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Check and remove missing values
print("Missing values before cleaning:")
print(df.isnull().sum())

df.dropna(inplace=True)

print("\nMissing values after cleaning:")
print(df.isnull().sum())
# Select input features
X = df[
    ["Age", "Salary", "Department",
     "Job_Satisfaction", "Years_At_Company"]
]

# Select target
y = df["Attrition"]

# Convert department names into numbers
preprocessor = ColumnTransformer(
    transformers=[
        ("department", OneHotEncoder(handle_unknown="ignore"),
         ["Department"])
    ],
    remainder="passthrough"
)

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create machine learning pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100, random_state=42
    ))
])

# Train the model
model.fit(X_train, y_train)
joblib.dump(model, "attrition_model.pkl")

print("Model saved successfully!")
# Make predictions
y_pred = model.predict(X_test)

# Check model performance
accuracy = accuracy_score(y_test, y_pred)

print("================================")
print(" EMPLOYEE ATTRITION PREDICTION")
print("================================")
print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))