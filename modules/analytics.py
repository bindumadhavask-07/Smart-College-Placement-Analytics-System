import numpy as np
def calculate_average_cgpa(df):
    cgpa = df["CGPA"].to_numpy()
    average = np.mean(cgpa)
    return average
def calculate_placement_percentage(df):
    total_students = len(df)
    if total_students == 0:
        return 0
    placed_students = np.sum(
        df["Status"] == "Placed"
    )
    percentage = (placed_students / total_students) * 100
    return percentage
def calculate_unplaced_percentage(df):
    total_students = len(df)
    if total_students == 0:
        return 0
    unplaced_students = np.sum(
        df["Status"] == "Not Placed"
    )
    percentage = (unplaced_students / total_students) * 100
    return percentage
