import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart College Placement Analytics",
    page_icon="🎓",
    layout="wide"
)

CSV_FILE = "students.csv"

ELIGIBILITY_CGPA = 7.0

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #0B0B0B;
    color: white;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #151515;
    border-right: 2px solid #E50914;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* MAIN HEADINGS */
h1, h2, h3 {
    color: #FFFFFF !important;
    font-weight: 700;
}

/* PARAGRAPHS AND LABELS */
p, label, .stMarkdown {
    color: #E5E5E5;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background-color: #191919;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #E50914;
    box-shadow: 0px 4px 12px rgba(229,9,20,0.15);
}

[data-testid="stMetricLabel"] {
    color: #BBBBBB !important;
}

[data-testid="stMetricValue"] {
    color: #FF303A !important;
}

/* BUTTONS */
.stButton > button {
    background-color: #E50914;
    color: white !important;
    border: none;
    border-radius: 8px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #B20710;
    color: white !important;
    border: 1px solid #FF303A;
}

/* INPUT FIELDS */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background-color: #202020 !important;
    color: white !important;
    border: 1px solid #555555;
    border-radius: 7px;
}

/* DATAFRAME */
[data-testid="stDataFrame"] {
    border: 1px solid #E50914;
    border-radius: 10px;
}

/* SELECT BOX */
[data-baseweb="select"] * {
    color: white !important;
}

/* DIVIDERS */
hr {
    border-color: #E50914;
}

/* FORM */
[data-testid="stForm"] {
    background-color: #151515;
    padding: 20px;
    border: 1px solid #333333;
    border-radius: 12px;
}

/* SUCCESS MESSAGE */
[data-testid="stAlert"] {
    border-radius: 8px;
}

/* SIDEBAR RADIO */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: #202020;
    padding: 9px;
    border-radius: 7px;
    margin-bottom: 5px;
}

/* DOWNLOAD BUTTON */
.stDownloadButton button {
    background-color: #E50914;
    color: white;
}

/* METRIC CARD TEXT */
.metric-card {
    background-color: #191919;
    border-left: 5px solid #E50914;
    padding: 20px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DATA STRUCTURES
# ==========================================

# LINKED LIST

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class StudentLinkedList:

    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    def display(self):
        students = []
        temp = self.head

        while temp:
            students.append(temp.data)
            temp = temp.next

        return students


# QUEUE

class InterviewQueue:

    def __init__(self):
        self.queue = []

    def enqueue(self, student):
        self.queue.append(student)

    def dequeue(self):
        if self.queue:
            return self.queue.pop(0)
        return None

    def display(self):
        return self.queue


# SELECTION SORT - DESCENDING CGPA

def selection_sort(data):

    students = data.copy()

    for i in range(len(students)):

        max_index = i

        for j in range(i + 1, len(students)):

            if float(students[j]["CGPA"]) > float(
                students[max_index]["CGPA"]
            ):
                max_index = j

        students[i], students[max_index] = (
            students[max_index], students[i]
        )

    return students


# BINARY SEARCH - SEARCH BY USN

def binary_search(data, target):

    low = 0
    high = len(data) - 1

    while low <= high:

        mid = (low + high) // 2

        current = str(data[mid]["USN"]).upper()

        if current == target.upper():
            return data[mid]

        elif current < target.upper():
            low = mid + 1

        else:
            high = mid - 1

    return None


# ==========================================
# CSV MANAGEMENT
# ==========================================

COLUMNS = [
    "Name",
    "USN",
    "Department",
    "CGPA",
    "Skills",
    "Status",
    "Company"
]


def load_data():

    if os.path.exists(CSV_FILE):

        df = pd.read_csv(CSV_FILE)

        for col in COLUMNS:
            if col not in df.columns:
                df[col] = ""

        df["USN"] = df["USN"].fillna("").astype(str)
        df["CGPA"] = pd.to_numeric(df["CGPA"], errors="coerce")
        df["Status"] = df["Status"].fillna("Not Placed")
        df["Company"] = df["Company"].fillna("")
        df["Name"] = df["Name"].fillna("")
        df["Department"] = df["Department"].fillna("")
        df["Skills"] = df["Skills"].fillna("")

        return df[COLUMNS]

    return pd.DataFrame(columns=COLUMNS)


if "students" not in st.session_state:
    st.session_state.students = load_data()

if "interview_queue" not in st.session_state:
    st.session_state.interview_queue = []


def save_data():
    st.session_state.students.to_csv(CSV_FILE, index=False)


# ==========================================
# LINKED LIST CREATION
# ==========================================

def get_linked_list():

    linked_list = StudentLinkedList()

    for _, row in st.session_state.students.iterrows():
        linked_list.insert(row.to_dict())

    return linked_list


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🎓 PLACEMENT PORTAL")

st.sidebar.caption("Smart College Analytics")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Student Registration",
        "Student Records",
        "Eligibility Analysis",
        "Top 10 Rankings",
        "Interview Queue",
        "Company Statistics",
        "Student Search"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    f"Eligibility CGPA: {ELIGIBILITY_CGPA}"
)

st.sidebar.caption("Samsung SIC Hackathon Project")


# ==========================================
# COMMON DATA
# ==========================================

df = st.session_state.students

total_students = len(df)

if total_students > 0:

    placed_students = len(
        df[df["Status"].str.lower() == "placed"]
    )

    not_placed = total_students - placed_students

    avg_cgpa = df["CGPA"].mean()

    placement_percentage = (
        placed_students / total_students
    ) * 100

else:

    placed_students = 0
    not_placed = 0
    avg_cgpa = 0
    placement_percentage = 0


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">🎓 Smart College Placement Analytics</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Student Placement Management and Analytics Dashboard"
    )

    st.divider()

    # METRIC CARDS

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Students", total_students)

    with col2:
        st.metric("Placed Students", placed_students)

    with col3:
        st.metric(
            "Placement Percentage",
            f"{placement_percentage:.2f}%"
        )

    with col4:
        st.metric("Average CGPA", f"{avg_cgpa:.2f}")

    st.divider()

    if total_students == 0:

        st.info(
            "No student records found. "
            "Register students or upload your CSV file."
        )

    else:

        col1, col2 = st.columns(2)

        # DEPARTMENT-WISE PLACEMENT

        with col1:

            st.subheader("Department-wise Placement")

            dept_data = df.copy()

            dept_data["Placed"] = (
                dept_data["Status"].str.lower() == "placed"
            ).astype(int)

            dept_stats = dept_data.groupby(
                "Department"
            ).agg(
                Total=("USN", "count"),
                Placed=("Placed", "sum")
            )

            dept_stats["Percentage"] = (
                dept_stats["Placed"] /
                dept_stats["Total"] * 100
            )

            fig, ax = plt.subplots(figsize=(7, 4))

            ax.bar(
                dept_stats.index,
                dept_stats["Percentage"]
            )

            ax.set_ylabel("Placement Percentage")
            ax.set_ylim(0, 100)
            ax.set_title("Department Placement Performance")

            st.pyplot(fig)
            plt.close(fig)

        # PLACEMENT STATUS

        with col2:

            st.subheader("Placement Status")

            fig, ax = plt.subplots(figsize=(6, 4))

            ax.pie(
                [placed_students, not_placed],
                labels=["Placed", "Not Placed"],
                autopct="%1.1f%%",
                startangle=90
            )

            ax.set_title("Student Placement Distribution")

            st.pyplot(fig)
            plt.close(fig)

        st.divider()

        # TOP STUDENTS

        st.subheader("🏆 Top 5 Students")

        valid_students = df.dropna(subset=["CGPA"])

        ranked = selection_sort(
            valid_students.to_dict("records")
        )

        if ranked:

            top_df = pd.DataFrame(ranked[:5])
            top_df.insert(
                0, "Rank", range(1, len(top_df) + 1)
            )

            st.dataframe(
                top_df[
                    ["Rank", "Name", "USN", "Department", "CGPA"]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        st.subheader("Recent Student Records")

        st.dataframe(
            df.tail(5),
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# STUDENT REGISTRATION
# ==========================================

elif page == "Student Registration":

    st.title("📝 Student Registration")

    st.write("Enter student information below.")

    with st.form("student_registration"):

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input("Student Name")

            usn = st.text_input("USN")

            department = st.selectbox(
                "Department",
                ["CSE", "ISE", "ECE", "AIML", "ME", "CIVIL", "EEE"]
            )

            cgpa = st.number_input(
                "CGPA",
                min_value=0.0,
                max_value=10.0,
                value=7.0,
                step=0.1
            )

        with col2:

            skills = st.text_input(
                "Skills",
                placeholder="Java, Python, SQL"
            )

            status = st.selectbox(
                "Placement Status",
                ["Not Placed", "Placed"]
            )

            company = st.text_input(
                "Company Name (if placed)"
            )

        submit = st.form_submit_button(
            "Register Student",
            use_container_width=True
        )

        if submit:

            if not name.strip() or not usn.strip():

                st.error("Name and USN are required.")

            elif (
                usn.strip().upper() in
                df["USN"].str.upper().values
            ):

                st.error("Duplicate USN is not allowed.")

            elif status == "Placed" and not company.strip():

                st.error("Enter the company name for placed students.")

            else:

                new_student = pd.DataFrame([{
                    "Name": name.strip(),
                    "USN": usn.strip().upper(),
                    "Department": department,
                    "CGPA": cgpa,
                    "Skills": skills.strip(),
                    "Status": status,
                    "Company": company.strip()
                }])

                st.session_state.students = pd.concat(
                    [df, new_student],
                    ignore_index=True
                )

                save_data()

                st.success(
                    f"Student {name} registered successfully!"
                )

                st.rerun()


# ==========================================
# STUDENT RECORDS
# ==========================================

elif page == "Student Records":

    st.title("📋 Student Records")

    if df.empty:

        st.info("No student records available.")

    else:

        st.subheader("All Student Information")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Delete Student Record")

        delete_usn = st.text_input(
            "Enter USN to delete"
        )

        if st.button("Delete Student"):

            if delete_usn.strip().upper() in (
                df["USN"].str.upper().values
            ):

                st.session_state.students = df[
                    df["USN"].str.upper()
                    != delete_usn.strip().upper()
                ].reset_index(drop=True)

                save_data()

                st.success("Student record deleted.")

                st.rerun()

            else:

                st.error("USN not found.")

        st.download_button(
            "Download Student CSV",
            df.to_csv(index=False),
            file_name="students.csv",
            mime="text/csv"
        )


# ==========================================
# ELIGIBILITY ANALYSIS
# ==========================================

elif page == "Eligibility Analysis":

    st.title("🎯 Student Eligibility Analysis")

    threshold = st.slider(
        "Select Minimum Eligibility CGPA",
        min_value=0.0,
        max_value=10.0,
        value=ELIGIBILITY_CGPA,
        step=0.1
    )

    if df.empty:

        st.info("Register students to view eligibility.")

    else:

        eligible = df[df["CGPA"] > threshold]

        not_eligible = df[df["CGPA"] <= threshold]

        col1, col2 = st.columns(2)

        col1.metric("Eligible Students", len(eligible))
        col2.metric("Non-Eligible Students", len(not_eligible))

        st.subheader("Eligible Students")

        st.dataframe(
            eligible,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Non-Eligible Students")

        st.dataframe(
            not_eligible,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# TOP 10 RANKINGS
# ==========================================

elif page == "Top 10 Rankings":

    st.title("🏆 Top 10 Student Rankings")

    if df.empty:

        st.info("No student records available.")

    else:

        valid_df = df.dropna(subset=["CGPA"])

        ranked = selection_sort(
            valid_df.to_dict("records")
        )

        top10 = pd.DataFrame(ranked[:10])

        top10.insert(
            0, "Rank", range(1, len(top10) + 1)
        )

        st.dataframe(
            top10[
                ["Rank", "Name", "USN", "Department", "CGPA"]
            ],
            use_container_width=True,
            hide_index=True
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.bar(
            top10["Name"],
            top10["CGPA"]
        )

        ax.set_title("Top 10 Students Based on CGPA")
        ax.set_ylabel("CGPA")
        ax.set_ylim(0, 10)

        plt.xticks(rotation=30)

        st.pyplot(fig)
        plt.close(fig)


# ==========================================
# INTERVIEW QUEUE
# ==========================================

elif page == "Interview Queue":

    st.title("📞 Interview Management Queue")

    st.write("FIFO - First In, First Out")

    available_students = df[
        df["Status"].str.lower() != "placed"
    ]

    if available_students.empty:

        st.info("No unplaced students available.")

    else:

        selected_student = st.selectbox(
            "Select Student",
            available_students["USN"].tolist()
        )

        if st.button("Add to Interview Queue"):

            if selected_student not in [
                s["USN"]
                for s in st.session_state.interview_queue
            ]:

                student = df[
                    df["USN"] == selected_student
                ].iloc[0].to_dict()

                st.session_state.interview_queue.append(
                    student
                )

                st.success("Student added to queue.")

            else:

                st.warning("Student already in the queue.")

    st.divider()

    st.subheader("Current Interview Queue")

    queue = st.session_state.interview_queue

    if queue:

        queue_df = pd.DataFrame([
            {
                "Position": i + 1,
                "Name": student["Name"],
                "USN": student["USN"],
                "Department": student["Department"]
            }
            for i, student in enumerate(queue)
        ])

        st.dataframe(
            queue_df,
            use_container_width=True,
            hide_index=True
        )

        if st.button("Process Next Student"):

            completed = queue.pop(0)

            st.success(
                f"{completed['Name']} processed from interview queue."
            )

            st.rerun()

        if st.button("Clear Queue"):

            st.session_state.interview_queue = []

            st.rerun()

    else:

        st.info("Interview queue is empty.")


# ==========================================
# COMPANY STATISTICS
# ==========================================

elif page == "Company Statistics":

    st.title("🏢 Company-wise Recruitment Statistics")

    placed_df = df[
        (df["Status"].str.lower() == "placed") &
        (df["Company"].str.strip() != "")
    ]

    if placed_df.empty:

        st.info("No company recruitment records available.")

    else:

        company_stats = placed_df.groupby(
            "Company"
        ).size().reset_index(name="Students Recruited")

        company_stats = company_stats.sort_values(
            "Students Recruited",
            ascending=False
        )

        st.dataframe(
            company_stats,
            use_container_width=True,
            hide_index=True
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.bar(
            company_stats["Company"],
            company_stats["Students Recruited"]
        )

        ax.set_title("Company-wise Recruitment")
        ax.set_ylabel("Students Recruited")

        plt.xticks(rotation=30)

        st.pyplot(fig)
        plt.close(fig)


# ==========================================
# STUDENT SEARCH - BINARY SEARCH
# ==========================================

elif page == "Student Search":

    st.title("🔍 Search Student by USN")

    search_usn = st.text_input(
        "Enter Student USN",
        placeholder="Example: 1DB24CS001"
    )

    if st.button("Search Student"):

        if df.empty:

            st.warning("No student records available.")

        elif not search_usn.strip():

            st.warning("Enter a USN to search.")

        else:

            # Binary search requires sorted USNs.

            sorted_records = sorted(
                df.to_dict("records"),
                key=lambda x: str(x["USN"]).upper()
            )

            result = binary_search(
                sorted_records,
                search_usn.strip()
            )

            if result:

                st.success("Student found!")

                result_df = pd.DataFrame([result])

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.error("Student not found.")


# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "Smart College Placement Analytics System"
)

st.sidebar.caption(
    "Developed using Python & Streamlit"
)
