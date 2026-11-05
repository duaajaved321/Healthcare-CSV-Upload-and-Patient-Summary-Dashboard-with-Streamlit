import numpy as np
import pandas as pd
import streamlit as st


st.title("DATA SUMMARY")

required_keys = ["data", "patient_id", "datetime_column", "vitals"]
if any(key not in st.session_state for key in required_keys):
    st.warning("Please upload a CSV and save the column selection on the main page first.")
    st.stop()

data = st.session_state["data"]
vitals = st.session_state["vitals"]

if not vitals:
    st.info("No vital columns have been selected. Return to the main page and select at least one.")
    st.stop()

for vital in vitals:
    if vital not in data.columns:
        st.warning(f"The selected column '{vital}' is not in the current dataset.")
        continue

    st.subheader(vital)

    # Convert safely in case the uploaded CSV contains unexpected text values.
    numeric_values = pd.to_numeric(data[vital], errors="coerce")
    finite_values = numeric_values[np.isfinite(numeric_values)]

    if finite_values.empty:
        st.info(f"No valid numeric values are available for {vital}.")
        continue

    minimum = float(finite_values.min())
    maximum = float(finite_values.max())

    if minimum < maximum:
        selected_range = st.slider(
            f"Select {vital} Range",
            min_value=minimum,
            max_value=maximum,
            value=(minimum, maximum),
            step=(maximum - minimum) / 100,
            key=f"range_{vital}",
        )
        in_range = numeric_values.between(
            selected_range[0],
            selected_range[1],
        )
    else:
        st.info(f"All available records for {vital} have the same value: {minimum:g}.")
        in_range = numeric_values.eq(minimum)

    filtered_values = numeric_values[in_range]
    frequency_table = (
        filtered_values.value_counts()
        .sort_index()
        .rename_axis(vital)
        .reset_index(name="Number of Records")
    )

    st.caption(f"{int(in_range.sum())} records are within the selected range.")
    st.dataframe(frequency_table, use_container_width=True)

    if not frequency_table.empty:
        st.bar_chart(
            frequency_table,
            x=vital,
            y="Number of Records",
            use_container_width=True,
        )
