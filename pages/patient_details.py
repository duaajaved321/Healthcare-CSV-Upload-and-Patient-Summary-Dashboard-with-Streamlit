import numpy as np
import pandas as pd
import streamlit as st


st.title("PATIENT DETAILS")

required_keys = [
    "data",
    "patient_id",
    "datetime_column",
    "vitals",
]

if any(key not in st.session_state for key in required_keys):
    st.warning("Please upload a CSV and save the column selection on the main page first.")
    st.stop()

data = st.session_state["data"]
patient_id = st.session_state["patient_id"]
datetime_column = st.session_state["datetime_column"]
vitals = st.session_state["vitals"]

if data.empty:
    st.warning("The uploaded dataset has no records.")
    st.stop()

patient_values = data[patient_id].dropna().unique().tolist()
if not patient_values:
    st.warning(f"No patient IDs were found in the '{patient_id}' column.")
    st.stop()

selected_patient = st.selectbox(
    "Select Patient ID",
    options=patient_values,
    key="selected_patient",
)

patient_data = data.loc[data[patient_id] == selected_patient].copy()
patient_data[datetime_column] = pd.to_datetime(
    patient_data[datetime_column],
    errors="coerce",
)

# Rows without a valid date cannot be placed correctly on a timeline.
patient_data = patient_data.dropna(subset=[datetime_column])
if patient_data.empty:
    st.warning(
        "No valid date/time values were found for this patient, so a latest "
        "visit or time-series chart cannot be displayed."
    )
    st.stop()

patient_data = patient_data.sort_values(by=datetime_column)

st.subheader("Latest Visit Details")
latest_record = patient_data.iloc[-1]
st.dataframe(
    latest_record.to_frame().T,
    use_container_width=True,
)

st.subheader("All Patient Records")
st.dataframe(patient_data, use_container_width=True)

st.subheader("Vitals Over Time")

if not vitals:
    st.info("No vital columns have been selected.")
else:
    for vital in vitals:
        if vital not in patient_data.columns:
            st.warning(f"The selected column '{vital}' is not in the current dataset.")
            continue

        numeric_values = pd.to_numeric(patient_data[vital], errors="coerce")
        chart_data = pd.DataFrame(
            {
                datetime_column: patient_data[datetime_column],
                vital: numeric_values,
            }
        )
        chart_data = chart_data.replace([np.inf, -np.inf], np.nan).dropna()

        st.write(f"### {vital}")

        if chart_data.empty:
            st.info(f"No valid numeric values are available for {vital} for this patient.")
            continue

        st.line_chart(
            chart_data,
            x=datetime_column,
            y=vital,
            use_container_width=True,
        )
