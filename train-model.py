import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("dataset/students.csv")

df["Assignment"] = df["Assignment"].replace({"Yes": 1, "No": 0})

X = df[["Study_Hours", "Attendance", "Previous_Marks", "Assignment"]]
y = df["Final_Score"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model/student_model.pkl")