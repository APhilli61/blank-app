import streamlit as st

st.title("IR35 Day Rate Calculator")

# Inputs
day_rate = st.slider("Day Rate (£)", 600, 1500, 1000, 50)
days_year = st.slider("Working Days per Year", 180, 260, 220, 5)
travel_week = st.slider("Weekly Travel & Hotel Costs (£)", 0, 1000, 600, 50)
umbrella_week = st.slider("Weekly Umbrella Fees (£)", 0, 100, 25, 5)
tax_rate = st.slider("Estimated Tax Rate", 0.2, 0.6, 0.45, 0.01)

# Calculations
gross_annual = day_rate * days_year
travel_annual = travel_week * 52
umbrella_annual = umbrella_week * 52
taxable_amount = gross_annual - umbrella_annual
tax = taxable_amount * tax_rate
net = taxable_amount - tax

# Outputs
st.subheader("Results")
st.write(f"**Gross Annual:** £{gross_annual:,.0f}")
st.write(f"**Tax & NI:** £{tax:,.0f}")
st.write(f"**Umbrella Fees:** £{umbrella_annual:,.0f}")
st.write(f"**Net Take Home:** £{net:,.0f}")
st.write(f"**Travel Reimbursed Separately:** £{travel_annual:,.0f}")

