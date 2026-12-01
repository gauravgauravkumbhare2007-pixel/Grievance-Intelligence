import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Grievance Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("Grievance Root-Cause Intelligence")
st.subheader("Repeat Complaint Prevention Dashboard")

df = pd.read_csv("data/complaints.csv")

# Summary
col1, col2, col3 = st.columns(3)

col1.metric("Total Complaints", len(df))
col2.metric("Departments", df["department"].nunique())
col3.metric("Districts", df["district"].nunique())

st.divider()

# Department Analysis
st.header("Department-wise Complaints")

department_data = df["department"].value_counts()

st.bar_chart(department_data)

# District Analysis
st.header("District-wise Complaints")

district_data = df["district"].value_counts()

st.bar_chart(district_data)

# Location Analysis
st.header("Repeated Complaint Locations")

location_data = (
    df.groupby(["department", "district", "location"])
    .size()
    .reset_index(name="complaint_count")
)

repeated = location_data[
    location_data["complaint_count"] >= 2
]

st.dataframe(repeated, use_container_width=True)

# Complete Dataset
st.header("All Complaints")

st.dataframe(df, use_container_width=True)

st.success("Dashboard loaded successfully!")
st.header("Repeat Complaint Analysis")

if "department" in df.columns:
    st.subheader("Department-wise Repeat Complaints")
    st.bar_chart(df["department"].value_counts())

if "location" in df.columns:
    st.subheader("Location-wise Complaints")
    st.bar_chart(df["location"].value_counts())

st.success("Repeat Complaint Analysis Completed!")