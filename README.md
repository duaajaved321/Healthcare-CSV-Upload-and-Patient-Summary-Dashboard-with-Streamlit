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

## Sample Dataset

The repository includes `vitalsign.csv`. Profiling the committed file found:

| Profile item | Result |
|---|---:|
| Records | 1,038 |
| Columns | 11 |
| Unique subject IDs | 54 |
| Unique stay IDs | 206 |
| Parseable timestamps | 1,038 / 1,038 |
| Exact duplicate rows | 0 |
| Duplicate `subject_id + stay_id + charttime` keys | 0 |
| Records per subject | 1–142 (median: 11) |

The file contains the identifier/time fields `subject_id`, `stay_id`, and `charttime`; numeric observations for temperature, heart rate, respiratory rate, oxygen saturation, systolic/diastolic blood pressure, and pain; and a categorical `rhythm` field.

## Evaluation

**Evaluation basis:** the bundled `vitalsign.csv` and the current repository source code were reviewed. The figures below are descriptive checks on this sample file—not model-performance metrics and not evidence of clinical validity.

### Missing-value profile

| Field | Missing records | Missing |
|---|---:|---:|
| Temperature | 459 / 1,038 | 44.2% |
| Heart rate | 30 / 1,038 | 2.9% |
| Respiratory rate | 48 / 1,038 | 4.6% |
| Oxygen saturation | 67 / 1,038 | 6.5% |
| Systolic blood pressure | 40 / 1,038 | 3.9% |
| Diastolic blood pressure | 40 / 1,038 | 3.9% |
| Pain | 302 / 1,038 | 29.1% |
| Rhythm | 1,005 / 1,038 | 96.8% |

Temperature, pain, and especially rhythm have substantial missingness. The summary charts are based on available numeric observations; missing values are not imputed.

### Observed numeric ranges

| Field | Minimum | Maximum |
|---|---:|---:|
| Temperature | 31.4 | 104.9 |
| Heart rate | 47 | 179 |
| Respiratory rate | 8 | 40 |
| Oxygen saturation | 10 | 100 |
| Systolic blood pressure | 11 | 200 |
| Diastolic blood pressure | 32 | 184 |
| Pain | 0 | 10 |

These are the raw minimum and maximum values in the sample, **not validated clinical ranges**. Some values are unusual and should be checked against the original data and measurement units before interpretation. The application currently displays values but does not apply clinical plausibility rules, correct outliers, or infer units.

### Source-code behavior review

The following behaviors were confirmed by reviewing the implementation:

- The upload page handles common CSV parsing errors and stops on an empty dataset.
- A new uploaded file triggers a reset of saved column selections.
- The summary page converts selected fields to numeric values before creating range filters and frequency charts.
- The patient page parses timestamps, drops rows with invalid dates, sorts the remaining records, and displays the latest dated row.

This was a **dataset profile and source-code review**, not a full automated or browser-based test run. No load test, response-time benchmark, security assessment, or independent clinical validation was performed.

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
