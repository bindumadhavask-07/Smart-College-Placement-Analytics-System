import matplotlib.pyplot as plt
import streamlit as st

# Assumes df has "department" and "placement_status" columns.
department_stats = df.groupby("department").agg(
    total_students=("usn", "count"),
    placed_students=("placement_status", lambda values: (values == "Placed").sum()),
)
department_stats["placement_percentage"] = (
    department_stats["placed_students"] / department_stats["total_students"] * 100
)

fig, ax = plt.subplots()
ax.bar(department_stats.index, department_stats["placement_percentage"])
ax.set_title("Department-wise Placement Percentage")
ax.set_ylabel("Placement Percentage (%)")
ax.set_xlabel("Department")
ax.set_ylim(0, 100)

st.pyplot(fig)
