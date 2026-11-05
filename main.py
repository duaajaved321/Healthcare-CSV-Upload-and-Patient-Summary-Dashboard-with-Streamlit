import hashlib
import io

import pandas as pd
import streamlit as st


st.set_page_config(page_title="Healthcare Dashboard", layout="wide")
st.title("HEALTHCARE DASHBOARD")

uploaded_file = st.file_uploader(
    "Upload Patient Records CSV",
    type=["csv"],
    key="csv_uploader",
)

state_keys_to_clear = [
    "data",
    "patient_id",
    "datetime_column",
    "vitals",
    "file_signature",
    "patient_id_select",
    "datetime_column_select",
    "vitals_select",
    "selected_patient",
]

if uploaded_file is None:
    # Keep the saved dataset available while navigating between Streamlit pages.
    if "data" in st.session_state:
        st.info("The previously uploaded dataset is still available in this session.")
        if st.button("Clear Current Dataset"):
            for key in list(st.session_state.keys()):
                if key in state_keys_to_clear or str(key).startswith("range_"):
                    st.session_state.pop(key, None)
            st.success("Dataset cleared. Upload a new CSV file to continue.")
    else:
        st.info("Upload a CSV file to get started.")
    st.stop()

file_bytes = uploaded_file.getvalue()
file_signature = hashlib.sha256(file_bytes).hexdigest()

# A new file needs a fresh column configuration.
if st.session_state.get("file_signature") != file_signature:
    for key in list(st.session_state.keys()):
        if key in state_keys_to_clear or str(key).startswith("range_"):
            st.session_state.pop(key, None)
    st.session_state["file_signature"] = file_signature

try:
    data = pd.read_csv(io.BytesIO(file_bytes))
except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError) as error:
    st.error(f"Could not read this CSV file: {error}")
    st.stop()
except Exception as error:
    st.error(f"Something went wrong while reading the file: {error}")
    st.stop()

if data.empty or len(data.columns) == 0:
    st.error("The uploaded CSV file is empty. Please upload a CSV with records.")
    st.stop()

st.session_state["data"] = data

st.success("File uploaded successfully.")
st.subheader("Dataset Preview")
st.dataframe(data.head(10), use_container_width=True)

st.subheader("Configure Dataset Columns")
columns = data.columns.tolist()


def is_id_column(column_name):
    """Return True for columns that look like identifiers, not vital signs."""
    name = str(column_name).strip().lower()
    return (
        name == "id"
        or name.endswith("_id")
        or name.endswith(" id")
        or name.startswith("id_")
    )


patient_id_candidates = [
    column
    for column in columns
    if "patient" in str(column).lower()
    or "subject" in str(column).lower()
    or is_id_column(column)
]
default_patient_id = (
    patient_id_candidates[0] if patient_id_candidates else columns[0]
)

datetime_candidates = [
    column
    for column in columns
    if any(
        term in str(column).lower()
        for term in ("date", "time", "timestamp")
    )
    or pd.api.types.is_datetime64_any_dtype(data[column])
]
datetime_candidates = [
    column for column in datetime_candidates if column != default_patient_id
]
default_datetime = (
    datetime_candidates[0]
    if datetime_candidates
    else next(
        (column for column in columns if column != default_patient_id),
        default_patient_id,
    )
)

patient_id = st.selectbox(
    "Patient ID Column",
    options=columns,
    index=columns.index(default_patient_id),
    key="patient_id_select",
)

datetime_column = st.selectbox(
    "Date/Time Column",
    options=columns,
    index=columns.index(default_datetime),
    key="datetime_column_select",
)

numeric_columns = [
    column
    for column in data.select_dtypes(include="number").columns.tolist()
    if column not in {patient_id, datetime_column} and not is_id_column(column)
]

# Remove previously selected values if they are no longer valid options.
previous_vitals = st.session_state.get("vitals_select", [])
st.session_state["vitals_select"] = [
    vital for vital in previous_vitals if vital in numeric_columns
]

vitals = st.multiselect(
    "Vital Columns (numeric columns only)",
    options=numeric_columns,
    key="vitals_select",
)

if not numeric_columns:
    st.warning(
        "No numeric vital columns were found. Check that your vital-sign "
        "columns contain numeric values."
    )

if st.button("Save Column Selection"):
    if patient_id == datetime_column:
        st.error("Please select different columns for Patient ID and Date/Time.")
    elif not vitals:
        st.error("Please select at least one numeric vital column.")
    else:
        previous_patient_id = st.session_state.get("patient_id")
        if previous_patient_id != patient_id:
            st.session_state.pop("selected_patient", None)

        st.session_state["patient_id"] = patient_id
        st.session_state["datetime_column"] = datetime_column
        st.session_state["vitals"] = vitals
        st.success("Column selection saved. You can now open the other pages.")

if st.button("Get Summary"):
    st.subheader("Dataset Overview")
    metric_columns = st.columns(3)
    metric_columns[0].metric("Total Records", f"{len(data):,}")
    metric_columns[1].metric("Number of Columns", len(data.columns))
    metric_columns[2].metric(
        "Unique Patients",
        f"{data[patient_id].nunique(dropna=True):,}",
    )

    st.write("Data Dimensions:", data.shape)
    st.subheader("Columns and Data Types")
    dtypes = data.dtypes.astype(str).rename("Data Type").to_frame()
    st.dataframe(dtypes, use_container_width=True)
