# 🎓 Student Marks Analysis System

A full-featured desktop **Student Marks Analysis System** built with **Python**, **Tkinter**, **Pandas**, **Matplotlib**, and **ReportLab**. Designed for educators, administrators, and data science students to clean raw student score datasets, evaluate academic performance, visualize subject and grade trends, filter records interactively, and export formatted **Excel** and **PDF** reports.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Application Workflow](#application-workflow)
- [Dashboard Actions Reference](#dashboard-actions-reference)
- [Grading, Result & Performance Logic](#grading-result--performance-logic)
- [Module-by-Module Breakdown](#module-by-module-breakdown)
- [Dataset Requirements](#dataset-requirements)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [How to Run & Use](#how-to-run--use)
- [Exported Reports](#exported-reports)
- [Login & Security Note](#login--security-note)
- [Possible Enhancements](#possible-enhancements)

---

## Overview

Analyzing student performance across multiple subjects often starts with messy spreadsheets, manual grade calculations, and time-consuming report formatting. **Student Marks Analysis System** wraps the entire workflow—from **data cleaning** and **KPI aggregation** to **visual analytics** and **exportable PDF/Excel reporting**—inside an intuitive Tkinter desktop interface.

On login, the application automatically loads `dataset/StudentsPerformance.csv`, processes it through the modular analytics pipeline (`modules/`), and presents a searchable, filterable table paired with one-click charts and report exports.

---

## Key Features

- **Admin Login Portal:** Dedicated login window (`430x400`) with a **Show/Hide Password** toggle, validation dialogs, and a **Logout** confirmation flow that returns to the login screen.
- **Automated Data Cleaning:** Drops duplicate rows, imputes missing numeric fields using the **column median**, and fills missing text/categorical columns using the **mode**.
- **Automatic Feature Engineering:**
  - Generates sequential `Student ID` identifiers (`STU0001`, `STU0002`, …) when not already present.
  - Computes **Total Marks** and **Average Marks** across `math score`, `reading score`, and `writing score`.
  - Assigns letter **Grade** (`A`–`F`), **Result** (`Pass` / `Fail`), and **Performance** tier (`Excellent`, `Good`, `Average`, `Needs Improvement`).
- **Live Summary KPI Banner:** Displays **Total Students**, **Class Average**, **Passed**, and **Failed** counts in real time.
- **Interactive Search & Filtering:**
  - Full-table case-insensitive keyword search across all columns.
  - Dropdown filters for **Grade** (`All Grades`, `A`–`F`) and **Result** (`All Results`, `Pass`, `Fail`).
  - One-click **Show All** reset button.
- **Scrollable Student Table:** `ttk.Treeview` with both vertical and horizontal scrollbars. **Double-click** any row (or click **Student Details**) to open a popup showing every column value for that student.
- **Focused Performance Views:**
  - **Top 10 Students** ranked by `Total Marks`.
  - **Weak Students** filtered to `Performance == "Needs Improvement"`.
  - **Subject-wise Toppers** popup showing the highest score and `Student ID` for Math, Reading, and Writing.
- **Interactive Matplotlib Charts:**
  - **Average Marks by Subject** bar chart.
  - **Grade Distribution** pie chart with percentage labels.
- **Custom Dataset Upload:** Load external `.csv` or `.xlsx` files via a native file dialog.
- **Excel & PDF Exports:** Save the full processed dataset to `.xlsx` or generate a structured A4 PDF summary report.

---

## Application Workflow

```text
Launch main.py
      │
      ▼
Admin Login Window (Show/Hide Password)
      │  (Valid Credentials)
      ▼
Auto-Load dataset/StudentsPerformance.csv (or Upload .csv / .xlsx)
      │
      ▼
Data Processing Pipeline:
  1. modules/cleaning.py  ──► Drop duplicates, median/mode imputation
  2. Auto-assign Student ID (if missing)
  3. modules/analysis.py  ──► Total Marks & Average Marks
  4. modules/grades.py    ──► Grade (A–F), Result (Pass/Fail), Performance tier
      │
      ▼
Main Dashboard (KPI Bar + Search/Filters + 10 Action Buttons + Treeview Table)
      ├── Charts: Subject Bar Chart & Grade Pie Chart (Matplotlib)
      ├── Views: Top 10, Weak Students, Subject Toppers, Student Details
      └── Exports: Excel (.xlsx) & A4 PDF Report (ReportLab)
```

---

## Dashboard Actions Reference

The main dashboard provides a 2×5 grid of action buttons:

| Button | Action |
| --- | --- |
| **Upload Dataset** | Opens a file picker to load any `.csv` or `.xlsx` dataset with the required score columns |
| **Subject Analysis** | Opens a Matplotlib bar chart of average marks for Math, Reading, and Writing |
| **Grade Analysis** | Opens a Matplotlib pie chart displaying the percentage distribution of grades `A`–`F` |
| **Top 10 Students** | Filters the table to the top 10 students by `Total Marks` |
| **Weak Students** | Filters the table to students categorized as `Needs Improvement` (average `< 60`) |
| **Student Details** | Displays a popup containing all column values for the currently selected student row |
| **Subject Toppers** | Shows the highest-scoring student (`Student ID` & marks) for each of the three subjects |
| **Export Excel** | Saves the processed DataFrame (including calculated columns) to an `.xlsx` file |
| **Generate PDF** | Generates a formatted A4 PDF **Student Performance Report** via ReportLab |
| **Logout** | Prompts for confirmation, clears login fields, and returns to the Admin Login window |

> **Tip:** You can also **double-click** any row in the student records table to open **Student Details** directly.

---

## Grading, Result & Performance Logic

### Calculated Metrics

```python
Total Marks   = math score + reading score + writing score
Average Marks = (math score + reading score + writing score) / 3
```

### Grade Thresholds (`modules/grades.py`)

| Average Marks Range | Grade |
| :---: | :---: |
| `>= 90` | **A** |
| `80 – 89.99` | **B** |
| `70 – 79.99` | **C** |
| `60 – 69.99` | **D** |
| `40 – 59.99` | **E** |
| `< 40` | **F** |

### Pass / Fail & Performance Tiers (`main.py`)

| Metric | Condition | Label |
| --- | --- | --- |
| **Result** | `Average Marks >= 40` | `Pass` |
| **Result** | `Average Marks < 40` | `Fail` |
| **Performance** | `Average Marks >= 90` | `Excellent` |
| **Performance** | `Average Marks >= 75` | `Good` |
| **Performance** | `Average Marks >= 60` | `Average` |
| **Performance** | `Average Marks < 60` | `Needs Improvement` |

---

## Module-by-Module Breakdown

| File | Responsibility |
| --- | --- |
| `main.py` | Tkinter GUI, login/logout system, dataset validation, KPI summary bar, search/filters, Top 10 / Weak / Subject Toppers views, Excel & PDF exports |
| `modules/cleaning.py` | `clean_dataset(df)`: removes exact duplicate rows, fills numeric nulls with column median, fills `object` nulls with column mode |
| `modules/analysis.py` | `calculate_marks(df)`: adds `Total Marks` and `Average Marks` across the three subject score columns |
| `modules/grades.py` | `calculate_grade(marks)`: maps average marks to letter grades `A` through `F` |
| `modules/visualization.py` | `subject_graph(df)` (average marks bar chart) and `grade_graph(df)` (grade distribution pie chart) |
| `dataset/StudentsPerformance.csv` | Default student performance dataset loaded automatically after login |

---

## Dataset Requirements

Any custom `.csv` or `.xlsx` file uploaded via **Upload Dataset** must contain these exact required columns:

- `math score` (numeric)
- `reading score` (numeric)
- `writing score` (numeric)

Additional columns (such as demographic or categorical fields present in `StudentsPerformance.csv`) are preserved, cleaned, displayed in the table, included in search queries, and exported to Excel.

If a required column is missing, the app catches the `ValueError` and displays an informative **Dataset Error** dialog.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Language** | Python 3.x |
| **Desktop GUI** | Tkinter (`tk`, `ttk`, `filedialog`, `messagebox`) |
| **Data Processing** | Pandas |
| **Data Visualization** | Matplotlib (`pyplot`) |
| **PDF Reports** | ReportLab (`A4`, `canvas`) |
| **Excel I/O** | OpenPyXL (used by Pandas `.to_excel()` / `.read_excel()`) |

---

## Project Structure

```text
Student_Marks_Analysis/
├── main.py                          # Main Tkinter application & dashboard logic
├── modules/
│   ├── cleaning.py                  # Deduplication and median/mode imputation
│   ├── analysis.py                  # Total & average marks calculation
│   ├── grades.py                    # Grade mapping function (A–F)
│   └── visualization.py             # Matplotlib bar & pie chart functions
├── dataset/
│   └── StudentsPerformance.csv      # Default student marks dataset
├── requirements.txt                 # Python dependencies
├── .gitignore                       # Git ignore rules
└── README.md                        # Project documentation
```

---

## Prerequisites

- **Python 3.9+** with **Tkinter** installed (included by default in standard Windows/macOS Python installers)
- Dependencies listed in `requirements.txt`: `pandas`, `matplotlib`, `reportlab`, `openpyxl`

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/thippireddysamyukta/Student_Marks_Analysis.git
   cd Student_Marks_Analysis
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```powershell
   # Windows (PowerShell)
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   ```bash
   # macOS / Linux
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run & Use

Start the desktop application:

```bash
python main.py
```

1. Enter the admin credentials configured in `main.py` (`USERNAME` and `PASSWORD`) and click **LOGIN**.
2. Review the automatically loaded `dataset/StudentsPerformance.csv` data and live KPI summary bar.
3. Use the **Search** box, **Grade** dropdown, or **Result** dropdown and click **Apply Filter** to narrow records (click **Show All** to reset).
4. Click **Subject Analysis** or **Grade Analysis** to inspect Matplotlib charts.
5. Click **Top 10 Students**, **Weak Students**, **Subject Toppers**, or double-click any row for deeper inspection.
6. Export your findings using **Export Excel** or **Generate PDF**.
7. Click **Upload Dataset** at any time to analyze a different `.csv` or `.xlsx` file.

---

## Exported Reports

### Excel Report (`.xlsx`)
Exports the complete processed DataFrame—including original columns plus `Student ID`, `Total Marks`, `Average Marks`, `Grade`, `Result`, and `Performance`—without the DataFrame index.

### PDF Class Report (`.pdf`)
Generates a clean A4-sized **Student Performance Report** containing:
- Total Students & Class Average
- Highest & Lowest Total Marks
- Passed & Failed Student Counts
- Subject-wise Averages (Math, Reading, Writing)
- Grade Distribution (`Grade A` through `Grade F` counts)

Automatic page breaks are triggered when content approaches the bottom margin.

---

## Login & Security Note

The Admin Login screen uses hardcoded local demo credentials (`USERNAME` / `PASSWORD`) defined at the top of `main.py` strictly for demonstration purposes. For production or multi-user deployments, replace these with hashed credentials stored outside source code (e.g., environment variables or a secure database).

---

## Possible Enhancements

- Support configurable subject column names and pass/grade thresholds through the UI.
- Embed Matplotlib charts directly inside the PDF report and Tkinter window.
- Replace hardcoded demo credentials with salted password hashing (`bcrypt`/`argon2`) or SQLite user accounts.
- Add sorting by clicking column headers in the `ttk.Treeview` table.
- Add unit tests for `modules/cleaning.py`, `modules/analysis.py`, and `modules/grades.py`.
