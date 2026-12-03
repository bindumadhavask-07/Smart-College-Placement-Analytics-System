import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="DBIT Placement Analytics",
    page_icon="🎓",
    layout="wide"
)

FILE = "students.csv"
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root { --bg:#08090c; --panel:#121318; --panel2:#18191f; --ink:#f5f5f7; --muted:#a0a1aa; --line:#292a31; --red:#f04452; --red2:#b8162a; }
.stApp { position:relative; isolation:isolate; background:linear-gradient(135deg,#08090c 0%,#101014 48%,#09090b 100%); color:var(--ink); font-family:'DM Sans',sans-serif; }
/* Slow moving red ambient glow behind the dashboard */
.stApp::before, .stApp::after { content:""; position:fixed; inset:-24%; z-index:0; pointer-events:none; }
.stApp::before { background:radial-gradient(ellipse at 18% 20%,rgba(210,25,49,.32),transparent 30%),radial-gradient(ellipse at 78% 38%,rgba(124,12,33,.27),transparent 34%),radial-gradient(ellipse at 52% 92%,rgba(91,15,27,.20),transparent 30%); filter:blur(34px); animation:ambientDrift 22s ease-in-out infinite alternate; }
.stApp::after { inset:0; background:linear-gradient(115deg,transparent 25%,rgba(255,255,255,.018) 48%,transparent 68%); background-size:220% 100%; animation:ambientSweep 18s ease-in-out infinite; }
[data-testid="stMain"], [data-testid="stSidebar"], [data-testid="stHeader"] { position:relative; z-index:1; }
@keyframes ambientDrift { 0%{transform:translate3d(-2%,0,0) scale(1)} 50%{transform:translate3d(2%,2%,0) scale(1.06)} 100%{transform:translate3d(-1%,3%,0) scale(1.02)} }
@keyframes ambientSweep { 0%,15%{background-position:180% 0} 65%,100%{background-position:-180% 0} }
@keyframes riseIn { from{opacity:0;transform:translateY(14px)} to{opacity:1;transform:translateY(0)} }
@keyframes softPulse { 0%,100%{box-shadow:0 8px 28px rgba(0,0,0,.22),inset 0 1px rgba(255,255,255,.025)} 50%{box-shadow:0 10px 32px rgba(240,68,82,.10),inset 0 1px rgba(255,255,255,.04)} }
[data-testid="stHeader"] { background:rgba(8,9,12,.45); }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#111114 0%,#09090b 100%); border-right:1px solid #28282e; }
[data-testid="stSidebar"] [data-testid="stSidebarContent"] { padding-top:1rem; }
.top-brand { display:flex; align-items:center; gap:12px; flex-wrap:wrap; padding:13px 18px; min-height:66px; border:1px solid #323239; border-left:3px solid #e33443; border-radius:14px; background:linear-gradient(110deg,rgba(32,20,23,.96),rgba(17,17,21,.96)); box-shadow:0 8px 28px rgba(0,0,0,.25); }
.brand-cap { font-size:1.8rem; filter:drop-shadow(0 0 9px rgba(240,68,82,.35)); }
.brand-name { color:#fff; font-family:'Manrope',sans-serif; font-size:1.22rem; font-weight:800; letter-spacing:.01em; }
.brand-name b { color:#ff5966; }
.top-brand small { color:#aaaab3; flex-basis:100%; margin-left:49px; margin-top:-10px; font-size:.78rem; }
[data-testid="stRadio"] > div { gap:8px; justify-content:flex-end; flex-wrap:wrap; }
[data-testid="stRadio"] label { border:1px solid #34343b; border-radius:10px; background:#151519; padding:9px 14px!important; transition:all .2s ease; }
[data-testid="stRadio"] label:hover { border-color:#a93340; background:#211417; }
[data-testid="stRadio"] label:has(input:checked) { border-color:#e33443; background:linear-gradient(135deg,#e33443,#8e1021); box-shadow:0 5px 18px rgba(219,37,57,.2); }
@media(max-width:900px) { .top-brand { margin-bottom:10px; } [data-testid="stRadio"] > div { justify-content:flex-start; } }
.block-container { padding-top:2.2rem; padding-bottom:3rem; max-width:1450px; animation:riseIn .7s ease-out both; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#111114 0%,#09090b 100%); border-right:1px solid #28282e; }
[data-testid="stSidebar"] * { color:#e9e9ed; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding:7px 9px; border-radius:9px; transition:background .2s ease,color .2s ease; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background:rgba(240,68,82,.12); color:#ff737e; }
h1,h2,h3,h4 { color:var(--ink)!important; font-family:'Manrope',sans-serif!important; letter-spacing:-.03em; }
h1 { font-size:2.4rem!important; font-weight:800!important; }
h2 { font-size:1.2rem!important; font-weight:700!important; }
h3,h4 { font-weight:700!important; }
p, label, [data-testid="stCaptionContainer"] { color:#aaaab3; }
[data-testid="stMetric"] { background:linear-gradient(145deg,rgba(27,27,33,.97),rgba(17,17,21,.97)); border:1px solid #303037; border-top:2px solid #8e1e2b; border-radius:16px; padding:18px 20px; box-shadow:0 8px 28px rgba(0,0,0,.22),inset 0 1px rgba(255,255,255,.025); animation:softPulse 7s ease-in-out infinite; transition:transform .25s ease,border-color .25s ease; }
[data-testid="stMetric"]:hover { transform:translateY(-4px); border-color:#a93340; }
[data-testid="stMetricLabel"] { color:#aaaab3!important; font-size:.86rem!important; }
[data-testid="stMetricValue"] { color:#fff!important; font-family:'Manrope',sans-serif; font-size:1.8rem!important; font-weight:800!important; }
[data-testid="stMetricDelta"] { color:#ff737e!important; font-size:.78rem; }
[data-testid="stVerticalBlockBorderWrapper"] { border-radius:18px; }
.stButton>button, .stDownloadButton>button { border-radius:10px; border:1px solid #fa5965; background:linear-gradient(135deg,#e33443,#a90e23); color:white; font-weight:700; padding:.55rem 1rem; transition:transform .2s ease,box-shadow .2s ease; }
.stButton>button:hover, .stDownloadButton>button:hover { background:linear-gradient(135deg,#f24b58,#bd172e); color:white; transform:translateY(-2px); box-shadow:0 7px 20px rgba(219,37,57,.25); }
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input,[data-testid="stSelectbox"]>div,[data-testid="stMultiSelect"]>div { background:#17171c!important; color:#f5f5f7!important; border-color:#35353d!important; }
[data-baseweb="select"]>div { background:#17171c; border-color:#35353d; }
hr { border-color:#292a31; }
@media (prefers-reduced-motion: reduce) { *,*::before,*::after { animation-duration:.01ms!important; animation-iteration-count:1!important; scroll-behavior:auto!important; transition-duration:.01ms!important; } }
</style>
""", unsafe_allow_html=True)



if not os.path.exists(FILE):
     df = pd.DataFrame(columns=[
        "Name",
        "USN",
        "Department",
        "CGPA",
        "Skills",
        "Placement Status"
    ])
     df.to_csv(FILE,index=False)
def load_data():

    df = pd.read_csv(FILE, dtype={"USN": str})

    if not df.empty:
        df["CGPA"] = pd.to_numeric(
            df["CGPA"], errors="coerce"
        )

    return df
# Brand and page navigation in the top bar
brand_col, nav_col = st.columns([1.1, 2.2], vertical_alignment="center")
with brand_col:
    st.markdown(
        "<div class='top-brand'><span class='brand-cap'>🎓</span><span class='brand-name'>DBIT <b>PLACEMENT</b></span>"
        "<small>Smart College Placement System</small></div>",
        unsafe_allow_html=True,
    )
with nav_col:
    page = st.radio(
        "Navigation",
        ["Dashboard", "Registration", "Student Records"],
        horizontal=True,
        label_visibility="collapsed",
        key="top_navigation",
    )

if page=="Dashboard":
    df = load_data()
    st.markdown("<div style='color:#ff5966;font-weight:700;letter-spacing:.1em;font-size:.76rem'>CAREER OUTCOMES · DBIT</div>", unsafe_allow_html=True)
    st.title("Placement overview")
    st.caption("Don Bosco Institute of Technology, Bengaluru  ·  Student placement snapshot")

    if len(df) == 0:
        st.warning("No student records available. Register students first.")
    else:
        df = df.copy()
        df["Department"] = df["Department"].fillna("Unknown")
        df["Placement Status"] = df["Placement Status"].fillna("Not Placed")
        df["CGPA"] = pd.to_numeric(df["CGPA"], errors="coerce")
        departments = sorted(df["Department"].unique().tolist())
        selected_departments = st.multiselect("Departments", departments, default=departments, placeholder="All departments")
        view = df[df["Department"].isin(selected_departments)]

        total = len(view)
        placed = int(view["Placement Status"].astype(str).str.strip().str.casefold().eq("placed").sum())
        not_placed = total - placed
        percentage = placed / total * 100 if total else 0
        avg_cgpa = view["CGPA"].mean()
        department_count = view["Department"].nunique()

        st.markdown("#### At a glance")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total students", f"{total:,}", help="Students in the selected departments")
        c2.metric("Placed", f"{placed:,}", f"{percentage:.1f}% of students")
        c3.metric("Awaiting placement", f"{not_placed:,}")
        c4.metric("Average CGPA", f"{avg_cgpa:.2f}" if pd.notna(avg_cgpa) else "—", "out of 10")

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        left, right = st.columns([1, 1.35], gap="large")
        with left:
            st.markdown("#### Placement outcomes")
            st.caption("Share of students placed so far")
            status = view["Placement Status"].astype(str).str.strip().replace("", "Not Placed").value_counts()
            if status.empty:
                st.info("No placement data for this selection.")
            else:
                fig, ax = plt.subplots(figsize=(5.2, 3.5), facecolor="#121318")
                colors = ["#f04452" if str(label).casefold() == "placed" else "#45454d" for label in status.index]
                wedges, _ = ax.pie(status.values, colors=colors, startangle=90, counterclock=False,
                                   wedgeprops={"width": .30, "edgecolor": "#121318", "linewidth": 3})
                ax.text(0, .08, f"{percentage:.0f}%", ha="center", va="center", fontsize=25, weight="bold", color="#f5f5f7")
                ax.text(0, -.19, "PLACED", ha="center", va="center", fontsize=9, weight="bold", color="#aaaab3")
                ax.legend(wedges, [f"{k}  ·  {v}" for k, v in status.items()], loc="lower center", bbox_to_anchor=(.5, -.08), ncol=2, frameon=False, fontsize=9)
                ax.set(aspect="equal")
                fig.tight_layout()
                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

        with right:
            st.markdown("#### Students by department")
            st.caption(f"{department_count} departments in the current view")
            dept = view["Department"].value_counts().sort_values()
            if dept.empty:
                st.info("No department data for this selection.")
            else:
                fig, ax = plt.subplots(figsize=(7, 3.5), facecolor="#121318")
                bars = ax.barh(dept.index.astype(str), dept.values, color="#e33443", height=.58)
                ax.bar_label(bars, padding=7, color="#d0d0d5", fontsize=9)
                ax.set_xlabel("Number of students", color="#aaaab3", fontsize=9)
                ax.spines[["top", "right", "left"]].set_visible(False)
                ax.spines["bottom"].set_color("#e5eaf2")
                ax.tick_params(axis="y", length=0, colors="#526178")
                ax.tick_params(axis="x", length=0, colors="#718096")
                ax.grid(axis="x", color="#292a31", linewidth=.8)
                ax.set_axisbelow(True)
                ax.set_xlim(0, max(dept.values) * 1.18)
                fig.tight_layout()
                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

        st.markdown("#### Academic profile")
        cgpa_values = view["CGPA"].dropna()
        if cgpa_values.empty:
            st.info("No valid CGPA values available for this selection.")
        else:
            fig, ax = plt.subplots(figsize=(10, 2.5), facecolor="#121318")
            ax.hist(cgpa_values, bins=np.arange(0, 11, 1), color="#d72b3d", edgecolor="#292a31", linewidth=2)
            ax.set_xlim(0, 10)
            ax.set_xticks(range(0, 11))
            ax.set_xlabel("CGPA", color="#aaaab3", fontsize=9)
            ax.set_ylabel("Students", color="#aaaab3", fontsize=9)
            ax.spines[["top", "right", "left"]].set_visible(False)
            ax.spines["bottom"].set_color("#e5eaf2")
            ax.tick_params(colors="#718096", length=0)
            ax.grid(axis="y", color="#292a31", linewidth=.8)
            ax.set_axisbelow(True)
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)


# --------------------------------
# 7. STUDENT REGISTRATION
# --------------------------------

elif page == "Registration":

    st.title("📝 Student Registration")

    st.subheader("Enter Student Details")

    name = st.text_input("Student Name")

    usn = st.text_input("USN")

    department = st.selectbox(
        "Department",
        ["CSE", "ISE", "ECE", "AIML", "ME", "CIVIL"]
    )

    cgpa = st.number_input(
        "CGPA",
        min_value=0.0,
        max_value=10.0,
        value=0.0,
        step=0.1
    )

    skills = st.text_input(
        "Skills",
        placeholder="Python, Java, SQL"
    )

    status = st.selectbox(
        "Placement Status",
        ["Not Placed", "Placed"]
    )

    if st.button("➕ Register Student"):

        if not name.strip() or not usn.strip():

            st.error("Please enter Student Name and USN.")

        else:

            df = load_data()

            # CHECK DUPLICATE USN

            if usn.strip().upper() in df["USN"].str.upper().values:

                st.error("USN already exists!")

            else:

                # CREATE NEW STUDENT

                new_student = pd.DataFrame([{
                    "Name": name.strip(),
                    "USN": usn.strip().upper(),
                    "Department": department,
                    "CGPA": cgpa,
                    "Skills": skills.strip(),
                    "Placement Status": status
                }])

                # SAVE TO CSV

                new_student.to_csv(
                    FILE,
                    mode="a",
                    header=False,
                    index=False
                )

                st.success(
                    "Student Registered Successfully!"
                )

                st.rerun()


# --------------------------------
# 8. STUDENT RECORDS
# --------------------------------

elif page == "Student Records":

    st.title("📋 Student Records")

    df = load_data()

    if len(df) == 0:

        st.warning("No student records found.")

    else:

        # SEARCH STUDENT

        search = st.text_input(
            "Search by Student Name or USN"
        )

        if search:

            df = df[
                df["Name"].str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                df["USN"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        # DISPLAY RECORDS

        st.write("Total Records:", len(df))

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # DOWNLOAD RECORDS

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Student Records",
            data=csv,
            file_name="DBIT_Student_Records.csv",
            mime="text/csv"
        )



