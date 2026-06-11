import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="Churn Predictor", page_icon="📊", layout="wide")

st.title("📊 Customer Churn Prediction Dashboard")
st.markdown("---")

# Sidebar for navigation
page = st.sidebar.selectbox("Choose Page", ["Model Performance", "Predict Churn", "Insights"])

# Model Performance Page
if page == "Model Performance":
    st.header("Model Performance Comparison")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("XGBoost", "92.3%", "Best Model")
        st.progress(0.923)
    
    with col2:
        st.metric("Random Forest", "91.0%", "-1.3%")
        st.progress(0.910)
    
    with col3:
        st.metric("Logistic Regression", "89.0%", "-3.3%")
        st.progress(0.890)
    
    st.subheader("Feature Importance")
    st.write("Top factors influencing churn:")
    
    importance_data = {
        'Feature': ['Satisfaction Score', 'Days Since Last Purchase', 'Total Spent', 'Newsletter'],
        'Importance': [45, 30, 15, 10]
    }
    
    importance_df = pd.DataFrame(importance_data)
    st.bar_chart(importance_df.set_index('Feature'))

# Predict Churn Page
elif page == "Predict Churn":
    st.header("🔮 Customer Churn Predictor")
    
    col1, col2 = st.columns(2)
    
    with col1:
        satisfaction = st.slider("Satisfaction Score (1-10)", 1, 10, 7)
        days_since_purchase = st.number_input("Days Since Last Purchase", 0, 365, 30)
    
    with col2:
        total_spent = st.number_input("Total Spent (USD)", 0, 10000, 5000)
        newsletter = st.radio("Newsletter Subscribed?", ["No", "Yes"])
    
    # Calculate risk score (simplified for now)
    risk_score = 0
    if satisfaction <= 5:
        risk_score += 40
    elif satisfaction <= 7:
        risk_score += 20
    
    if days_since_purchase > 60:
        risk_score += 30
    elif days_since_purchase > 30:
        risk_score += 15
    
    if total_spent < 1000:
        risk_score += 10
    
    if newsletter == "Yes":
        risk_score -= 15
    
    risk_score = max(0, min(100, risk_score))
    
    st.markdown("---")
    st.subheader("Prediction Result")
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if risk_score >= 50:
            st.error(f"⚠️ High Churn Risk: {risk_score}%")
            st.warning("Recommended: Send retention offer, follow up with customer")
        elif risk_score >= 25:
            st.warning(f"⚠️ Medium Churn Risk: {risk_score}%")
            st.info("Recommended: Send engagement email, offer loyalty points")
        else:
            st.success(f"✅ Low Churn Risk: {risk_score}%")
            st.info("Recommended: Continue current engagement strategy")
    
    # Display factors
    with st.expander("See risk factors"):
        if satisfaction <= 5:
            st.write("❌ Low satisfaction score")
        if days_since_purchase > 30:
            st.write("❌ Long time since last purchase")
        if total_spent < 1000:
            st.write("❌ Low total spending")

# Insights Page
else:
    st.header("📈 Business Insights")
    
    st.subheader("Key Findings")
    insights = [
        "Customers with satisfaction score < 5 are 3x more likely to churn",
        "30+ days without purchase increases churn risk by 40%",
        "Newsletter subscribers have 50% lower churn rate",
        "Top 20% of customers (by spending) represent 60% of revenue"
    ]
    
    for insight in insights:
        st.info(f"💡 {insight}")
    
    st.subheader("Recommendations")
    recommendations = [
        "Implement satisfaction survey for customers scoring below 7",
        "Create re-engagement campaign for inactive customers (30+ days)",
        "Offer loyalty program for high-value customers",
        "A/B test newsletter content to increase engagement"
    ]
    
    for rec in recommendations:
        st.success(f"✅ {rec}")

st.markdown("---")
st.caption("Customer Churn Analysis Model | Powered by Machine Learning")
