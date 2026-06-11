import streamlit as st

st.title("Customer Churn Analysis Dashboard")

st.header("Model Performance")
st.write("XGBoost Accuracy: 92.3%")
st.write("Random Forest Accuracy: 91.0%")
st.write("Logistic Regression Accuracy: 89.0%")

st.header("Key Findings")
st.write("1. Satisfaction score is the most important factor")
st.write("2. Days since last purchase predicts churn")
st.write("3. Newsletter subscribers have lower churn rates")

st.header("Recommendations")
st.write("- Focus on improving customer satisfaction")
st.write("- Engage customers who haven't purchased in 30+ days")
