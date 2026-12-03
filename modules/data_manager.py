from os import name
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "students.csv"
def load_students():
    df = pd.read_csv(CSV_FILE)
    return df
def display_students(df):
    print(df)
def add_student(df, name, usn, department, cgpa, skills, status):
    new_student = {
        "Name": name,
        "USN": usn,
        "Department": department,
        "CGPA": cgpa,
        "Skills": skills,
        "Status": status
    }
    df.loc[len(df)] = new_student
    return df
def save_students(df):
    df.to_csv(CSV_FILE, index=False)
