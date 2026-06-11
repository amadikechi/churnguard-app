import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="ChurnGuard Pro - Customer Intelligence Platform",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stButton > button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.5rem;
        transition: all 0.3s;
    }
    .stButton > button:hover {
        background-color: #45a049;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .risk-high {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    .risk-medium {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
    }
    .risk-low {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    </style>
""", unsafe_allow_html=True)

# Header
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.title("🔮 ChurnGuard Pro")
    st.markdown("<p style='text-align: center; color: #666;'>AI-Powered Customer Intelligence Platform</p>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/artificial-intelligence.png", width=80)
    st.markdown("## ChurnGuard Pro")
    st.markdown("v2.0 | Enterprise Edition")
    st.markdown("---")
    
    # Input section
    st.markdown("### 📝 Customer Information")
    
    # Customer Demographics
    customer_name = st.text_input("Customer Name", placeholder="e.g., John Doe")
    
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=18, max_value=100, value=35)
    with col2:
        tenure_months = st.number_input("Tenure (Months)", min_value=0, max_value=120, value=12)
    
    # Transaction Behavior
    st.markdown("#### 💳 Transaction Behavior")
    col1, col2 = st.columns(2)
    with col1:
        total_spent = st.number_input("Total Spent (USD)", min_value=0, max_value=50000, value=2500, step=100)
        avg_order_value = st.number_input("Avg Order Value (USD)", min_value=0, max_value=5000, value=150, step=10)
    with col2:
        purchase_frequency = st.number_input("Purchases/ Month", min_value=0, max_value=50, value=3, step=1)
        days_since_purchase = st.number_input("Days Since Last Purchase", min_value=0, max_value=365, value=15)
    
    # Engagement Metrics
    st.markdown("#### 📧 Engagement Metrics")
    col1, col2 = st.columns(2)
    with col1:
        satisfaction_score = st.slider("Satisfaction Score", 1, 10, 7)
        newsletter = st.radio("Newsletter Subscribed", ["✅ Yes", "❌ No"], horizontal=True)
    with col2:
        support_tickets = st.number_input("Support Tickets (Last 6 months)", min_value=0, max_value=20, value=1)
        returns_count = st.number_input("Returns Count", min_value=0, max_value=10, value=0)
    
    # Predict button
    st.markdown("---")
    predict_btn = st.button("🚀 PREDICT CHURN RISK", use_container_width=True)

# Main content area
if predict_btn:
    # Calculate Churn Risk Score
    risk_score = 0
    risk_factors = []
    
    # Satisfaction impact
    if satisfaction_score <= 4:
        risk_score += 40
        risk_factors.append("Very low satisfaction score")
    elif satisfaction_score <= 6:
        risk_score += 25
        risk_factors.append("Below average satisfaction")
    elif satisfaction_score <= 8:
        risk_score += 10
    
    # Recency impact
    if days_since_purchase > 90:
        risk_score += 35
        risk_factors.append("Inactive for 90+ days")
    elif days_since_purchase > 60:
        risk_score += 25
        risk_factors.append("No purchase in 60+ days")
    elif days_since_purchase > 30:
        risk_score += 15
        risk_factors.append("30+ days since last purchase")
    
    # Spending impact
    monthly_spend = total_spent / max(tenure_months, 1)
    if monthly_spend < 50:
        risk_score += 20
        risk_factors.append("Low monthly spending (<$50)")
    elif monthly_spend < 100:
        risk_score += 10
    
    # Support & Returns impact
    if support_tickets > 5:
        risk_score += 25
        risk_factors.append("High number of support tickets")
    elif support_tickets > 3:
        risk_score += 15
    
    if returns_count > 3:
        risk_score += 20
        risk_factors.append("Multiple returns")
    
    # Newsletter impact (lowers risk)
    if newsletter == "✅ Yes":
        risk_score -= 15
    else:
        risk_score += 10
    
    # Tenure impact (longer tenure = lower risk)
    if tenure_months > 24:
        risk_score -= 10
    elif tenure_months < 6:
        risk_score += 15
    
    # Normalize risk score
    risk_score = max(0, min(100, risk_score))
    
    # Determine Churn Risk Level
    if risk_score >= 60:
        risk_level = "Critical"
        risk_color = "risk-high"
        risk_icon = "🔴"
        retention_strategy = "Immediate intervention required: Personal outreach, special offer, priority support"
    elif risk_score >= 35:
        risk_level = "Moderate"
        risk_color = "risk-medium"
        risk_icon = "🟡"
        retention_strategy = "Proactive engagement: Send personalized email, loyalty points, satisfaction survey"
    else:
        risk_level = "Low"
        risk_color = "risk-low"
        risk_icon = "🟢"
        retention_strategy = "Maintain engagement: Regular newsletter, exclusive previews, referral program"
    
    # Determine Customer Segment
    if total_spent > 10000 and tenure_months > 12:
        customer_segment = "Platinum VIP"
        segment_icon = "💎"
        ltv_range = "$5,000 - $15,000"
    elif total_spent > 5000 or tenure_months > 18:
        customer_segment = "Gold Member"
        segment_icon = "🥇"
        ltv_range = "$2,500 - $5,000"
    elif total_spent > 1000 or purchase_frequency > 3:
        customer_segment = "Silver Regular"
        segment_icon = "🥈"
        ltv_range = "$1,000 - $2,500"
    else:
        customer_segment = "Bronze Newcomer"
        segment_icon = "🥉"
        ltv_range = "$500 - $1,000"
    
    # Calculate Predicted Lifetime Value (LTV)
    base_ltv = total_spent * 1.5
    if risk_score < 30:
        ltv_multiplier = 2.5
    elif risk_score < 60:
        ltv_multiplier = 1.5
    else:
        ltv_multiplier = 0.8
    
    predicted_ltv = base_ltv * ltv_multiplier * (tenure_months / 12)
    predicted_ltv = round(predicted_ltv, 2)
    
    # Display Results in a professional layout
    st.markdown("---")
    st.markdown("## 📊 Prediction Results")
    
    # Top 3 KPI cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card {risk_color}">
            <h3>{risk_icon} Churn Risk</h3>
            <h1 style="font-size: 48px;">{risk_score}%</h1>
            <p>Level: {risk_level}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>{segment_icon} Customer Segment</h3>
            <h2 style="font-size: 32px;">{customer_segment}</h2>
            <p>Based on spending & loyalty</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>💰 Predicted LTV</h3>
            <h1 style="font-size: 42px;">${predicted_ltv:,.0f}</h1>
            <p>Lifetime Value Estimate</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Detailed Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Risk Factors Identified")
        if risk_factors:
            for factor in risk_factors[:5]:
                st.warning(f"• {factor}")
        else:
            st.success("✅ No major risk factors detected")
        
        st.markdown("### 💡 Retention Strategy")
        st.info(retention_strategy)
    
    with col2:
        st.markdown("### 📈 Customer Analytics")
        
        # Create gauge chart for risk score
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = risk_score,
            title = {'text': "Risk Score", 'font': {'size': 24}},
            delta = {'reference': 50, 'increasing': {'color': "red"}},
            gauge = {
                'axis': {'range': [None, 100], 'tickwidth': 1},
                'bar': {'color': "darkred" if risk_score > 50 else "orange" if risk_score > 25 else "green"},
                'steps': [
                    {'range': [0, 25], 'color': "lightgreen"},
                    {'range': [25, 50], 'color': "yellow"},
                    {'range': [50, 75], 'color': "orange"},
                    {'range': [75, 100], 'color': "red"}],
                'threshold': {
                    'line': {'color': "black", 'width': 4},
                    'thickness': 0.75,
                    'value': 50}}))
        
        fig.update_layout(height=300, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig, use_container_width=True)
    
    # Actionable Recommendations
    st.markdown("---")
    st.markdown("## 🎯 Recommended Actions")
    
    rec_col1, rec_col2, rec_col3 = st.columns(3)
    
    with rec_col1:
        if risk_score >= 35:
            st.success("📞 **Immediate Action**\n\nSchedule a customer success call within 24 hours")
        else:
            st.success("📧 **Engagement Action**\n\nSend monthly newsletter with exclusive offers")
    
    with rec_col2:
        if newsletter == "❌ No":
            st.info("📱 **Newsletter Opt-in**\n\nOffer 15% discount for newsletter subscription")
        else:
            st.info("🎁 **Loyalty Reward**\n\nSend birthday discount + double points weekend")
    
    with rec_col3:
        if satisfaction_score < 7:
            st.warning("⭐ **Satisfaction Survey**\n\nSend NPS survey with incentive for completion")
        else:
            st.warning("🏆 **Referral Program**\n\nInvite to premium referral program")
    
    # Customer Summary (if name provided)
    if customer_name:
        st.markdown("---")
        st.markdown(f"### 📋 Customer Summary: {customer_name}")
        
        summary_data = {
            "Metric": ["Age", "Tenure", "Monthly Spend", "Avg Order Value", "Support Tickets", "Satisfaction"],
            "Value": [f"{age} years", f"{tenure_months} months", f"${monthly_spend:.0f}", f"${avg_order_value}", support_tickets, f"{satisfaction_score}/10"]
        }
        summary_df = pd.DataFrame(summary_data)
        st.dataframe(summary_df, use_container_width=True, hide_index=True)

else:
    # Welcome screen before prediction
    st.markdown("""
    <div style="text-align: center; padding: 3rem;">
        <h2>👋 Welcome to ChurnGuard Pro</h2>
        <p style="font-size: 18px; color: #666;">Enter customer information in the sidebar and click "PREDICT CHURN RISK" to get started</p>
        <br>
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 10px; color: white;">
            <h3>🚀 Key Features</h3>
            <p>✓ Real-time churn risk prediction</p>
            <p>✓ Customer segmentation & LTV forecasting</p>
            <p>✓ Actionable retention strategies</p>
            <p>✓ Professional analytics dashboard</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: #999; font-size: 12px;'>ChurnGuard Pro v2.0 | AI-Powered Customer Intelligence | © 2026</p>", unsafe_allow_html=True)
