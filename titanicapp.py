import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("titanic_model.pkl")

st.title("🚢 Titanic Survival Prediction")

st.write("Enter passenger details:")

# Inputs
pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["Male", "Female"])
age = st.number_input("Age", 0, 100, 25)
sibsp = st.number_input("Siblings/Spouses", 0, 10, 0)
parch = st.number_input("Parents/Children", 0, 10, 0)
fare = st.number_input("Fare", 0.0, 500.0, 10.0)
embarked = st.selectbox("Embarked", ["C", "Q", "S"])
has_cabin=0

# Encoding (same as training)
sex = 1 if sex == "Male" else 0

embarked_dict = {"C": 0, "Q": 1, "S": 2}
embarked = embarked_dict[embarked]

# Feature Engineering
family_size = sibsp + parch + 1
is_alone = 1 if family_size == 1 else 0

# Dummy Title (simplified)
title = 0  

# Input array (order must match training)
input_data = np.array([[pclass, sex, age, sibsp, parch, fare, embarked, title, family_size, is_alone,has_cabin]])

# Prediction
if st.button("Predict"):
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ Survived")
    else:
        st.error("❌ Not Survived")