import streamlit as st
import pandas as pd
import plotly.express as px
from Inference.predict_freight import predict_freight_cost
from Inference.predict_invoice_flag import predict_invoice_flag

"""Page Configuration"""

st.set_page_config(
    page_title="Vendor Invoice Intelligence System",
    page_icon="💸",
    layout="wide"
)

"""Header Section"""
st.markdown("""
#💸Vendor Invoice Intelligence System
### AI-Driven Freight Cost Prediction & Invoice Risk Flagging

This is the internal analytics portal leverages machine learning to
- **Forecast freight costs accurately**
- **Detect risky or abnormal vendor invoices**
- **Reduce financial leakage and manual workplace**
"""
)

st.divider()

#"""Side Bar"""
st.sidebar.title("🔎 Model Selection")
selected_model = st.sidebar.radio(
    "Choose Prediction Module",
    [
        "Freight Cost Prediction",
        "Invoice Manual Approval flag"
    ]
)
st.sidebar.markdown(
"""
**Business Impact**
- Improve cost forecasting
- Reduced invoice fraud and anomalies
- faster finance operations
"""
)

"""-----------------------"""
"""Freight Cost Prediction"""
"""-----------------------"""
if selected_model == "Freight Cost Prediction":
    st.subheader("Freight Cost Prediction")
    st.markdown("""
    **Objective**
    Predict freight cost for a vendor invoice using **Quantity** and **Invoice Dollars** 
    to support budgeting, forecasting, and vendor negotiations.    
    """)
    with st.form("Freight_Form"):
        col1, col2 = st.columns(2)

        with col1:
            quantity = st.number_input(
                "Quantity",
                min_value=1,
                value=1200
            )
        with col2:
            dollars = st.number_input(
                "Invoice Dollars",
                min_value=1.0,
                value=18500.0
            )

        submit_freight = st.form_submit_button("✨Predict Freight Cost")

        if submit_freight:
            input_data = {
                "Quantity": [quantity],
                "Dollars": [dollars]
            }

            prediction = predict_freight_cost(input_data)['Predicted_Freight']
            predicted_value = prediction[0]

            st.success("Prediction completed successfully🎉")
            st.metric(
                label="Estimated freight cost",
                value=f"${prediction[0]:,.2f}"
            )

            # Visualization
            chart_df = pd.DataFrame({
                "Type": ["Invoice Amount", "Predicted Freight"],
                "Value": [dollars, predicted_value]
            })

            fig = px.bar(
                chart_df,
                x="Type",
                y="Value",
                title="Invoice vs Predicted Freight Cost",
                text_auto=True
            )

            st.plotly_chart(fig, use_container_width=True)

#------------------------
# Invoice Flag Prediction
#------------------------
else:
    st.subheader("Invoice Manual Approval Prediction")

    st.markdown(
        """
    **Objective**
    Predict whether a vendor invoice should be **Flagged for manual approval**
    based on abnormal cost, freight, or delivery patterns.
    """
    )

    with st.form("Invoice_Flag_Form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            invoice_quantity = st.number_input(
                "Invoice Quantity",
                min_value=1,
                value=50
            )
            freight = st.number_input(
                "Freight Cost",
                min_value=0.0,
                value=1.73
            )
        with col2:
            invoice_dollars = st.number_input(
                "Invoice Dollars",
                min_value=1.0,
                value=352.95
            )
            total_item_quantity = st.number_input(
                "Total Item Quantity",
                min_value=1,
                value=162
            )
        with col3:
            total_item_dollars = st.number_input(
                "Total Item Dollars",
                min_value=1.0,
                value=2476.0
            )

        submit_flag = st.form_submit_button("Evaluate Invoice Risk")
    
    if submit_flag:
        input_data = {
            "Invoice Quantity": [invoice_quantity],
            "Invoice Dollars": [invoice_dollars],
            "Freight": [freight],
            "Total Item Quantity": [total_item_quantity],
            "Total Item Dollars": [total_item_dollars]
        }

        flag_prediction = predict_invoice_flag(input_data)['Predicted_Flag']

        is_flagged = bool(flag_prediction[0])

        if is_flagged:
            st.error("❌Invoice requires **Manual Approval")
            risk_value=1
        else:
            st.success("✅Invoice is safe for **Auto Approval**")
            risk_value=0

        # Risk Visualization
        risk_df = pd.DataFrame({
            "Status": ["Safe", "Flagged"],
            "Value": [1 - risk_value, risk_value]
        })

        fig = px.pie(
            risk_df,
            names="Status",
            values="Value",
            title="Invoice Risk Evaluation"
        )

        st.plotly_chart(fig, use_container_width=True)