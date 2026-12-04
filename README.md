# Healthcare CSV Upload & Patient Summary Dashboard

A multi-page **Streamlit dashboard for exploring patient observations stored in CSV files**. Upload a dataset, choose its patient identifier, date/time, and numeric vital-sign columns, then inspect overall distributions or an individual patient's history.

**This is a data-exploration and visualization project. It does not train an ML model, predict outcomes, detect deterioration, or provide medical advice.**

## Live Demo

- **Main dashboard:** https://health-care-dashboard.streamlit.app/
- **Patient history:** https://health-care-dashboard.streamlit.app/patient_details
- **Summary statistics:** https://health-care-dashboard.streamlit.app/data_summary

## Features

### Main dashboard
- Upload a CSV file and preview its first 10 rows.
- Select the patient ID and date/time columns.
- Select one or more numeric columns to explore as vital signs.
- View dataset dimensions, record count, unique patient count, and column data types.
- Keep the uploaded dataset and selected columns in Streamlit session state while navigating between pages.
- Detect a changed upload using a SHA-256 file signature and reset the previous column configuration.

### Summary statistics
- Filter each selected numeric column with a range slider.
- View the frequency of recorded values within the selected range.
- Explore the resulting frequency table and bar chart.
- Coerce non-numeric entries safely and exclude non-finite values from the available range.

### Patient history
- Select a patient and view their records in chronological order.
- Display the latest dated record and the full available history.
- Plot selected vital-sign values over time.
- Exclude rows with unparseable timestamps from the timeline.

## How It Works

```mermaid
flowchart TD
    A[Upload CSV] --> B[main.py: read and preview data]
    B --> C[Choose patient ID, date/time, and vital columns]
    C --> D[Save dataset and settings in Streamlit session state]
    D --> E[Summary statistics page]
    D --> F[Patient history page]
    E --> G[Range filters, frequency tables, and bar charts]
    F --> H[Chronological records, latest record, and time-series charts]
```

## Workflow

```mermaid
flowchart TD
    A[Upload CSV] --> B[Read and preview patient records]
    B --> C[Select patient ID, date/time, and vital columns]
    C --> D[Save data and selections in Streamlit session state]
    D --> E[Summary Statistics]
    D --> F[Patient History]
    E --> G[Filter values and view frequency tables and bar charts]
    F --> H[View latest record, patient history, and vital trends]
```

## Important Limitations

- This project is not a diagnostic, monitoring, triage, or clinical decision-support system.
- It does not validate units, detect clinically implausible measurements, impute missing observations, or flag abnormal vital signs.
- The patient-history page filters by the selected patient ID. It does not currently provide a separate stay/admission selector, so records from multiple stays for one patient may appear on the same timeline.
- There is no automated test suite in the repository.
- Dataset provenance and licensing details for the bundled CSV are not documented here. Verify the source and usage permissions before redistribution or operational use.
- The app code does not implement user authentication or role-based access. Do not upload identifiable patient information or protected health information to the public demo.

## Tech Stack

- **Python**
- **Streamlit** — interactive multi-page interface
- **Pandas** — CSV loading, filtering, and data manipulation
- **NumPy** — numeric and finite-value handling

## Project Structure

```text
Healthcare-CSV-Upload-and-Patient-Summary-Dashboard-with-Streamlit/
├── main.py
├── vitalsign.csv
├── requirements.txt
├── README.md
└── pages/
    ├── data_summary.py
    └── patient_details.py
```

## Run Locally

1. Clone the repository and open its directory.
2. (Optional) Create and activate a virtual environment.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run main.py
   ```

5. Open the local URL printed by Streamlit and upload a compatible CSV.

## CSV Requirements

Your CSV should include:
- A patient identifier column.
- A date/time column that Pandas can parse.
- At least one numeric column to explore as a vital-sign field.

Select the appropriate columns in the main dashboard. The app does not infer measurement units, so keep units documented with your source data and interpret plots accordingly.

---

**Intended use:** learning, exploratory data analysis, and visualization with tabular healthcare-style records. It is not intended for real-world clinical decisions.
