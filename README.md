# Healthcare Dashboard

## Live Demo & Page Links

* **Main App (CSV Upload & Overview):** https://health-care-dashboard.streamlit.app/
* **Page 1 — Patient History:** https://health-care-dashboard.streamlit.app/patient_details
* **Page 2 — Summary Statistics:** https://health-care-dashboard.streamlit.app/data_summary

I built this project using **Python, Streamlit, and Pandas**. It is a small multi-page dashboard where a user can upload patient records from a CSV file, select the columns to work with, explore vital-sign values, and view one patient's records over time.

## What the Dashboard Does

### 1. Main Page
- Upload a patient records CSV file.
- Preview the first 10 records.
- Select the Patient ID and Date/Time columns.
- Select numeric vital-sign columns.
- Save the column selections so the other pages can use them.
- View the number of records, unique patients, dataset dimensions, and column data types.

### 2. Data Summary Page
- Select a value range for each selected vital sign.
- Filter records using the selected range.
- View a frequency table and bar chart showing the number of records for each value.
- Handle missing or non-numeric values without stopping the whole page.

### 3. Patient Details Page
- Select a patient using the chosen Patient ID column.
- View the patient's records in date/time order.
- Display the latest available record.
- View line charts for selected vital signs over time.

## Project Structure

```text
Healthcare_Dashboard/
│
├── main.py
├── vitalsign.csv
├── requirements.txt
├── README.md
├── .gitignore
│
├── pages/
│   ├── data_summary.py
│   └── patient_details.py
│
├── .vscode/
│   └── settings.json
│
└── Milestone_ Healthcare CSV Upload and Patient Summary Dashboard.pdf
```

## Topics Covered

- Reading CSV files with Pandas
- Streamlit file uploader and widgets
- Streamlit session state
- Selecting dataset columns
- Filtering data with Pandas
- Handling missing and invalid values
- Displaying tables and charts
- Working with dates and patient records

## Tools Used

- Python
- Streamlit
- Pandas
- NumPy

## How to Run

1. Open this folder in VS Code or a terminal.
2. (Optional) Create and activate a virtual environment.
3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the dashboard from this folder:

   ```bash
   streamlit run main.py
   ```

5. Open the local URL shown in the terminal.
6. Upload a CSV file, select the required columns, and save the selection.

## CSV File Requirements

The uploaded CSV should contain:
- A patient identifier column.
- A date/time column with values that Pandas can parse.
- At least one numeric column for the vital signs you want to explore.

The project includes `vitalsign.csv` as a sample dataset. You can also upload another compatible CSV file.

## Notes

This dashboard is for learning, data exploration, and visualization. It does not provide medical diagnoses or treatment recommendations.
