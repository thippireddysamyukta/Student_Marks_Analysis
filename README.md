# 🎓 Student Marks Analysis System

A desktop **Student Marks Analysis System** built with **Python**, **Tkinter**, **Pandas**, **Matplotlib**, and **ReportLab**. Includes an admin login screen, automated dataset cleaning, grade and performance classification, interactive search & filtering, visualizations, and **Excel / PDF report generation**.

---

## Features

- **Admin Login Portal:** Password-protected entry with show/hide password toggle and logout flow (default local demo credentials configured in `main.py`).
- **Automated Data Cleaning (`modules/cleaning.py`):** Removes duplicate rows, imputes missing numeric values with the column median, and fills missing categorical values with the mode.
- **Marks & Performance Analytics (`modules/analysis.py`, `modules/grades.py`):**
  - Calculates **Total Marks** and **Average Marks** across `math score`, `reading score`, and `writing score`.
  - Assigns grades (`A` ≥ 90, `B` ≥ 80, `C` ≥ 70, `D` ≥ 60, `E` ≥ 40, `F` < 40).
  - Classifies Pass/Fail (`>= 40`) and Performance category (`Excellent`, `Good`, `Average`, `Needs Improvement`).
  - Auto-generates `Student ID` values (`STU0001`, …) if missing.
- **Interactive Dashboard & Filters:** Live KPI bar (Total, Average, Passed, Failed), search across all columns, Grade and Result dropdown filters, individual student details popup, Top 10 students, weak students, and subject-wise toppers.
- **Visualizations (`modules/visualization.py`):**
  - Bar chart of average marks by subject (`subject_graph`).
  - Pie chart of grade distribution (`grade_graph`).
- **Report Exports:**
  - **Excel Report (`.xlsx`)** via Pandas / `openpyxl`.
  - **PDF Class Report (`.pdf`)** via `reportlab` including class averages, pass/fail counts, subject averages, and grade distribution.
- **Default & Custom Datasets:** Auto-loads `dataset/StudentsPerformance.csv` on login and supports uploading custom `.csv` or `.xlsx` files.

---

## Tech Stack

| Component | Technology |
| --- | --- |
| Language | Python |
| Desktop GUI | Tkinter (`tk`, `ttk`) |
| Data Analysis | Pandas |
| Visualization | Matplotlib |
| PDF Generation | ReportLab |
| Excel Support | OpenPyXL |

---

## Project Structure

```text
Student_Marks_Analysis/
├── main.py                          # Tkinter GUI, login, filters, analytics & report export
├── modules/
│   ├── cleaning.py                  # Deduplication and median/mode imputation
│   ├── analysis.py                  # Total & average marks calculation
│   ├── grades.py                    # Grade mapping logic (A–F)
│   └── visualization.py             # Matplotlib subject bar & grade pie charts
├── dataset/
│   └── StudentsPerformance.csv      # Default student marks dataset
├── requirements.txt                 # Python dependencies
├── .gitignore
└── README.md
```

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/thippireddysamyukta/Student_Marks_Analysis.git
   cd Student_Marks_Analysis
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

```bash
python main.py
```

Sign in on the Admin Login window using the local demo credentials defined in `main.py` (`USERNAME` / `PASSWORD`). Once logged in, `dataset/StudentsPerformance.csv` loads automatically, or you can upload another `.csv`/`.xlsx` dataset containing `math score`, `reading score`, and `writing score`.
