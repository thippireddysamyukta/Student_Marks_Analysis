
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os

from modules.cleaning import clean_dataset
from modules.analysis import calculate_marks
from modules.grades import calculate_grade
from modules.visualization import subject_graph, grade_graph

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


# ==========================================
# 1. APPLICATION SETTINGS
# ==========================================

df = None

USERNAME = "admin"
PASSWORD = "Admin@123"

root = tk.Tk()
root.title("Student Marks Analysis System")
root.geometry("1250x750")
root.configure(bg="#f2f4f8")

root.withdraw()


# ==========================================
# 2. DATASET PROCESSING
# ==========================================

def process_dataset(data):

    data = clean_dataset(data)

    required = [
        "math score",
        "reading score",
        "writing score"
    ]

    for column in required:
        if column not in data.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    if "Student ID" not in data.columns:
        data.insert(
            0,
            "Student ID",
            [f"STU{i:04d}" for i in range(1, len(data) + 1)]
        )

    data = calculate_marks(data)

    data["Grade"] = data["Average Marks"].apply(
        calculate_grade
    )

    data["Result"] = data["Average Marks"].apply(
        lambda x: "Pass" if x >= 40 else "Fail"
    )

    def performance_category(mark):

        if mark >= 90:
            return "Excellent"
        elif mark >= 75:
            return "Good"
        elif mark >= 60:
            return "Average"
        else:
            return "Needs Improvement"

    data["Performance"] = data["Average Marks"].apply(
        performance_category
    )

    return data


# Automatically load dataset when the application starts

def load_default_dataset():

    global df

    path = os.path.join(
        "dataset",
        "StudentsPerformance.csv"
    )

    if os.path.exists(path):

        try:
            data = pd.read_csv(path)
            df = process_dataset(data)

        except Exception as error:
            messagebox.showerror(
                "Dataset Error",
                str(error)
            )


# ==========================================
# 3. LOGIN PAGE
# ==========================================

login = tk.Toplevel(root)
login.title("Admin Login")
login.geometry("430x400")
login.configure(bg="#f2f4f8")
login.resizable(False, False)

tk.Label(
    login,
    text="STUDENT ANALYTICS",
    font=("Arial", 21, "bold"),
    bg="#243b55",
    fg="white",
    pady=25
).pack(fill="x")

tk.Label(
    login,
    text="Admin Login",
    font=("Arial", 16, "bold"),
    bg="#f2f4f8"
).pack(pady=20)

tk.Label(
    login,
    text="Username",
    bg="#f2f4f8",
    font=("Arial", 11)
).pack()

username_entry = tk.Entry(
    login,
    font=("Arial", 12),
    width=28
)
username_entry.pack(pady=7)

tk.Label(
    login,
    text="Password",
    bg="#f2f4f8",
    font=("Arial", 11)
).pack()

password_entry = tk.Entry(
    login,
    font=("Arial", 12),
    width=28,
    show="*"
)
password_entry.pack(pady=7)


def check_login():

    username = username_entry.get().strip()
    password = password_entry.get()

    if username == USERNAME and password == PASSWORD:

        login.withdraw()
        root.deiconify()

        load_default_dataset()

        if df is not None:
            display_data()
            update_dashboard()

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid username or password!"
        )


def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_password.config(text="Hide Password")
    else:
        password_entry.config(show="*")
        show_password.config(text="Show Password")


show_password = tk.Button(
    login,
    text="Show Password",
    command=toggle_password,
    bg="#f2f4f8"
)
show_password.pack(pady=5)

tk.Button(
    login,
    text="LOGIN",
    command=check_login,
    font=("Arial", 12, "bold"),
    bg="#243b55",
    fg="white",
    width=18
).pack(pady=15)

login.protocol(
    "WM_DELETE_WINDOW",
    root.destroy
)


# ==========================================
# 4. DASHBOARD DESIGN
# ==========================================

title = tk.Label(
    root,
    text="STUDENT MARKS ANALYSIS SYSTEM",
    font=("Arial", 21, "bold"),
    bg="#243b55",
    fg="white",
    pady=18
)
title.pack(fill="x")


dashboard = tk.Label(
    root,
    text="Upload a student dataset",
    font=("Arial", 13, "bold"),
    bg="#dce6f1",
    pady=15
)
dashboard.pack(fill="x", padx=15, pady=10)


# ==========================================
# 5. DISPLAY STUDENT DATA
# ==========================================

def display_data(data=None):

    if data is None:
        data = df

    if data is None:
        return

    for item in table.get_children():
        table.delete(item)

    table["columns"] = list(data.columns)

    for column in data.columns:

        table.heading(
            column,
            text=column
        )

        table.column(
            column,
            width=145,
            minwidth=100
        )

    for _, row in data.iterrows():

        table.insert(
            "",
            "end",
            values=list(row)
        )


# ==========================================
# 6. DASHBOARD STATISTICS
# ==========================================

def update_dashboard():

    if df is None:
        dashboard.config(
            text="Please upload a dataset"
        )
        return

    total = len(df)

    average = df["Average Marks"].mean()

    passed = (df["Result"] == "Pass").sum()

    failed = (df["Result"] == "Fail").sum()

    dashboard.config(
        text=(
            f"Total Students: {total}   |   "
            f"Average: {average:.2f}   |   "
            f"Passed: {passed}   |   "
            f"Failed: {failed}"
        )
    )


# ==========================================
# 7. UPLOAD DATASET
# ==========================================

def upload_dataset():

    global df

    path = filedialog.askopenfilename(
        filetypes=[
            ("CSV Files", "*.csv"),
            ("Excel Files", "*.xlsx")
        ]
    )

    if not path:
        return

    try:

        if path.lower().endswith(".csv"):
            data = pd.read_csv(path)
        else:
            data = pd.read_excel(path)

        df = process_dataset(data)

        display_data()
        update_dashboard()

        messagebox.showinfo(
            "Success",
            "Dataset uploaded successfully!"
        )

    except Exception as error:

        messagebox.showerror(
            "Dataset Error",
            str(error)
        )


# ==========================================
# 8. STUDENT SEARCH
# ==========================================

def search_student():

    if df is None:
        return

    query = search_entry.get().strip().lower()

    if not query:
        apply_filters()
        return

    filtered = df[
        df.astype(str).apply(
            lambda column: column.str.lower().str.contains(
                query,
                regex=False,
                na=False
            )
        ).any(axis=1)
    ]

    display_data(filtered)

    if filtered.empty:
        messagebox.showinfo(
            "Search",
            "No matching records found."
        )


# ==========================================
# 9. GRADE AND RESULT FILTERS
# ==========================================

def apply_filters():

    if df is None:
        return

    filtered = df.copy()

    grade = grade_filter.get()
    result = result_filter.get()

    if grade != "All Grades":
        filtered = filtered[
            filtered["Grade"] == grade
        ]

    if result != "All Results":
        filtered = filtered[
            filtered["Result"] == result
        ]

    query = search_entry.get().strip().lower()

    if query:

        mask = filtered.astype(str).apply(
            lambda column: column.str.lower().str.contains(
                query,
                regex=False,
                na=False
            )
        ).any(axis=1)

        filtered = filtered[mask]

    display_data(filtered)


def reset_filters():

    search_entry.delete(0, tk.END)

    grade_filter.set("All Grades")
    result_filter.set("All Results")

    display_data()


# ==========================================
# 10. INDIVIDUAL STUDENT DETAILS
# ==========================================

def show_student_details():

    selected = table.selection()

    if not selected:

        messagebox.showwarning(
            "Select Student",
            "Please select a student from the table."
        )
        return

    values = table.item(
        selected[0],
        "values"
    )

    student_id = values[0]

    student = df[
        df["Student ID"].astype(str) == str(student_id)
    ]

    if student.empty:
        return

    record = student.iloc[0]

    details = "\n".join(
        [
            f"{column}: {record[column]}"
            for column in df.columns
        ]
    )

    messagebox.showinfo(
        "Student Details",
        details
    )


# ==========================================
# 11. TOP 10 STUDENTS
# ==========================================

def show_toppers():

    if df is None:
        return

    top = df.nlargest(
        10,
        "Total Marks"
    )

    display_data(top)


# ==========================================
# 12. WEAK STUDENTS
# ==========================================

def show_weak_students():

    if df is None:
        return

    weak = df[
        df["Performance"] == "Needs Improvement"
    ]

    display_data(weak)


# ==========================================
# 13. SUBJECT-WISE TOPPERS
# ==========================================

def show_subject_toppers():

    if df is None:
        return

    subjects = [
        "math score",
        "reading score",
        "writing score"
    ]

    result = []

    for subject in subjects:

        topper = df.loc[
            df[subject].idxmax()
        ]

        result.append(
            f"{subject.title()}: "
            f"{topper[subject]} marks "
            f"({topper['Student ID']})"
        )

    messagebox.showinfo(
        "Subject-wise Toppers",
        "\n\n".join(result)
    )


# ==========================================
# 14. SUBJECT AND GRADE GRAPHS
# ==========================================

def show_subject_graph():

    if df is not None:
        subject_graph(df)


def show_grade_graph():

    if df is not None:
        grade_graph(df)


# ==========================================
# 15. EXCEL REPORT
# ==========================================

def export_excel():

    if df is None:
        return

    path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[
            ("Excel Files", "*.xlsx")
        ]
    )

    if path:

        df.to_excel(
            path,
            index=False
        )

        messagebox.showinfo(
            "Success",
            "Excel report exported successfully!"
        )


# ==========================================
# 16. PDF CLASS REPORT
# ==========================================

def generate_pdf():

    if df is None:
        return

    path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[
            ("PDF Files", "*.pdf")
        ]
    )

    if not path:
        return

    pdf = canvas.Canvas(
        path,
        pagesize=A4
    )

    width, height = A4

    pdf.setFont("Helvetica-Bold", 18)

    pdf.drawString(
        50,
        height - 50,
        "STUDENT PERFORMANCE REPORT"
    )

    pdf.setFont("Helvetica", 11)

    lines = [
        f"Total Students: {len(df)}",
        f"Class Average: {df['Average Marks'].mean():.2f}",
        f"Highest Total Marks: {df['Total Marks'].max()}",
        f"Lowest Total Marks: {df['Total Marks'].min()}",
        f"Passed Students: {(df['Result'] == 'Pass').sum()}",
        f"Failed Students: {(df['Result'] == 'Fail').sum()}",
        "",
        "SUBJECT-WISE AVERAGE"
    ]

    subjects = [
        "math score",
        "reading score",
        "writing score"
    ]

    for subject in subjects:

        lines.append(
            f"{subject.title()}: "
            f"{df[subject].mean():.2f}"
        )

    lines.append("")
    lines.append("GRADE DISTRIBUTION")

    for grade, count in df["Grade"].value_counts().items():

        lines.append(
            f"Grade {grade}: {count} students"
        )

    y = height - 100

    for line in lines:

        if y < 60:

            pdf.showPage()
            pdf.setFont("Helvetica", 11)
            y = height - 50

        pdf.drawString(
            50,
            y,
            line
        )

        y -= 22

    pdf.save()

    messagebox.showinfo(
        "Success",
        "PDF report generated successfully!"
    )


# ==========================================
# 17. LOGOUT
# ==========================================

def logout():

    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:

        root.withdraw()

        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

        login.deiconify()
        login.lift()


# ==========================================
# 18. SEARCH AND FILTER SECTION
# ==========================================

search_frame = tk.Frame(
    root,
    bg="#f2f4f8"
)

search_frame.pack(pady=10)

tk.Label(
    search_frame,
    text="Search:",
    bg="#f2f4f8",
    font=("Arial", 11, "bold")
).pack(side="left", padx=5)

search_entry = tk.Entry(
    search_frame,
    width=22,
    font=("Arial", 11)
)

search_entry.pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Search",
    command=search_student
).pack(side="left", padx=5)

grade_filter = ttk.Combobox(
    search_frame,
    values=[
        "All Grades",
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
    ],
    width=12,
    state="readonly"
)

grade_filter.set("All Grades")
grade_filter.pack(side="left", padx=5)

result_filter = ttk.Combobox(
    search_frame,
    values=[
        "All Results",
        "Pass",
        "Fail"
    ],
    width=12,
    state="readonly"
)

result_filter.set("All Results")
result_filter.pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Apply Filter",
    command=apply_filters
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Show All",
    command=reset_filters
).pack(side="left", padx=5)


# ==========================================
# 19. APPLICATION BUTTONS
# ==========================================

buttons = tk.Frame(
    root,
    bg="#f2f4f8"
)

buttons.pack(pady=10)

button_details = [
    ("Upload Dataset", upload_dataset),
    ("Subject Analysis", show_subject_graph),
    ("Grade Analysis", show_grade_graph),
    ("Top 10 Students", show_toppers),
    ("Weak Students", show_weak_students),
    ("Student Details", show_student_details),
    ("Subject Toppers", show_subject_toppers),
    ("Export Excel", export_excel),
    ("Generate PDF", generate_pdf),
    ("Logout", logout)
]

for index, (text, command) in enumerate(button_details):

    tk.Button(
        buttons,
        text=text,
        command=command,
        width=17,
        font=("Arial", 10, "bold"),
        bg="#243b55",
        fg="white",
        pady=7
    ).grid(
        row=index // 5,
        column=index % 5,
        padx=5,
        pady=5
    )


# ==========================================
# 20. STUDENT RECORDS TABLE
# ==========================================

table_frame = tk.Frame(root)

table_frame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

table_frame.rowconfigure(0, weight=1)
table_frame.columnconfigure(0, weight=1)

table = ttk.Treeview(
    table_frame,
    show="headings"
)

vertical_scroll = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

horizontal_scroll = ttk.Scrollbar(
    table_frame,
    orient="horizontal",
    command=table.xview
)

table.configure(
    yscrollcommand=vertical_scroll.set,
    xscrollcommand=horizontal_scroll.set
)

table.grid(
    row=0,
    column=0,
    sticky="nsew"
)

vertical_scroll.grid(
    row=0,
    column=1,
    sticky="ns"
)

horizontal_scroll.grid(
    row=1,
    column=0,
    sticky="ew"
)

# Double-click a student to view details

table.bind(
    "<Double-1>",
    lambda event: show_student_details()
)


# ==========================================
# 21. START APPLICATION
# ==========================================

root.mainloop()
