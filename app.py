import re
import pandas as pd
import streamlit as st
from database import (
    create_table, add_patient, get_patients, search_patients,
    update_patient, delete_patient, get_patient
)

st.set_page_config(page_title="CarePoint | Hospital Management", page_icon="🏥", layout="wide")
create_table()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #f4f7fb; }
.block-container { padding-top: 1.6rem; padding-bottom: 2rem; max-width: 1440px; }
[data-testid="stSidebar"] { background: #102a43; }
[data-testid="stSidebar"] * { color: #f2f7fb !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding: 8px 10px; border-radius: 9px; }
.hero { background: linear-gradient(115deg,#102a43,#176b87); padding: 25px 28px; border-radius: 18px; color: white; margin-bottom: 22px; }
.hero h1 { font-family: Manrope,sans-serif; font-size: 30px; margin: 0 0 5px 0; color: white; }
.hero p { margin: 0; color: #d7edf4; font-size: 14px; }
.metric { background: white; border: 1px solid #e4ebf2; padding: 18px 20px; border-radius: 15px; box-shadow: 0 3px 14px rgba(16,42,67,.04); }
.metric-label { color: #60758a; font-size: 13px; font-weight: 600; }
.metric-value { color: #102a43; font-family: Manrope,sans-serif; font-size: 29px; font-weight: 800; margin-top: 4px; }
.section-title { color:#102a43; font-family:Manrope,sans-serif; font-size:22px; font-weight:800; margin: 10px 0 12px; }
.small-note { color:#64788b; font-size:13px; }
div[data-testid="stForm"] { background:white; border:1px solid #e4ebf2; border-radius:15px; padding:20px; }
.stButton button, .stFormSubmitButton button { border-radius:9px; font-weight:700; }
div[data-testid="stDataFrame"] { background:white; border-radius:12px; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🏥 CarePoint")
    st.caption("HOSPITAL MANAGEMENT SYSTEM")
    st.markdown("---")
    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Add Patient", "View Patients", "Search Patient", "Update Patient", "Delete Patient"],
        label_visibility="visible"
    )
    st.markdown("---")
    st.caption("Academic project • BCA 2026–27")
    st.caption("Python · Streamlit · SQLite")

patients = get_patients()
total = len(patients)

def header(title, subtitle):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)

def valid_patient(name, age, gender, disease, phone):
    if not name.strip() or not disease.strip() or not phone.strip():
        return "Please fill in all required fields."
    if age < 1 or age > 120:
        return "Please enter a valid age between 1 and 120."
    if not re.fullmatch(r"[0-9+\-\s]{7,15}", phone.strip()):
        return "Please enter a valid phone number (7–15 digits, +, spaces or hyphens)."
    return None

def show_table(rows):
    if rows:
        df = pd.DataFrame(rows)
        df = df.rename(columns={
            "id":"Patient ID", "name":"Patient Name", "age":"Age",
            "gender":"Gender", "disease":"Disease", "phone":"Phone",
            "created_at":"Created At"
        })
        keep = [c for c in ["Patient ID","Patient Name","Age","Gender","Disease","Phone","Created At"] if c in df.columns]
        st.dataframe(df[keep], use_container_width=True, hide_index=True)
    else:
        st.info("No patient records found yet.")

if page == "Dashboard":
    header("Hospital Management System", "A simple digital solution to manage and organize patient records.")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="metric"><div class="metric-label">TOTAL PATIENTS</div><div class="metric-value">{total}</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric"><div class="metric-label">PATIENT RECORDS</div><div class="metric-value">{total}</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric"><div class="metric-label">SYSTEM STATUS</div><div class="metric-value" style="color:#15956b">Active</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Welcome to CarePoint</div>', unsafe_allow_html=True)
    st.write("CarePoint helps hospital staff maintain patient information in one organized place.")
    st.info("Use the navigation menu to register a patient, view records, search, update or delete patient information.")
    st.markdown('<div class="section-title">Recent Patient Records</div>', unsafe_allow_html=True)
    show_table(patients[:5])
    st.markdown('<p class="small-note">Note: This academic demonstration stores records locally in an SQLite database.</p>', unsafe_allow_html=True)

elif page == "Add Patient":
    header("Add New Patient", "Register a patient and save their details to the database.")
    with st.form("add_patient_form", clear_on_submit=True):
        a,b = st.columns(2)
        with a:
            name = st.text_input("Patient name *", placeholder="Enter full name")
            age = st.number_input("Age *", min_value=1, max_value=120, value=18)
            gender = st.selectbox("Gender *", ["Female", "Male", "Other"])
        with b:
            disease = st.text_input("Disease / Problem *", placeholder="Enter disease or reason for visit")
            phone = st.text_input("Phone number *", placeholder="Enter contact number")
        submitted = st.form_submit_button("＋  Save Patient", type="primary", use_container_width=True)
        if submitted:
            error = valid_patient(name, age, gender, disease, phone)
            if error:
                st.error(error)
            else:
                pid = add_patient(name, age, gender, disease, phone)
                st.success(f"Patient registered successfully. Patient ID: {pid}")
                st.rerun()

elif page == "View Patients":
    header("Patient Records", "View all patient information stored in the system.")
    st.markdown(f"**Total records:** {total}")
    show_table(patients)
    if patients:
        csv = pd.DataFrame(patients).drop(columns=["created_at"], errors="ignore").to_csv(index=False).encode("utf-8")
        st.download_button("⬇ Download patient records (CSV)", csv, "patients.csv", "text/csv")

elif page == "Search Patient":
    header("Search Patient", "Find a patient using their name, patient ID, disease or phone number.")
    term = st.text_input("Search records", placeholder="Type a name, ID, disease or phone number")
    if term.strip():
        show_table(search_patients(term))
    else:
        st.caption("Enter a search term to display matching records.")

elif page == "Update Patient":
    header("Update Patient Details", "Select a patient record and edit the information.")
    if not patients:
        st.info("There are no patient records to update.")
    else:
        options = {f'ID {p["id"]} — {p["name"]}': p["id"] for p in patients}
        choice = st.selectbox("Select patient", list(options.keys()))
        p = get_patient(options[choice])
        with st.form("update_patient_form"):
            a,b = st.columns(2)
            with a:
                name = st.text_input("Patient name *", value=p["name"])
                age = st.number_input("Age *", min_value=1, max_value=120, value=int(p["age"]))
                gender = st.selectbox("Gender *", ["Female","Male","Other"], index=["Female","Male","Other"].index(p["gender"]) if p["gender"] in ["Female","Male","Other"] else 0)
            with b:
                disease = st.text_input("Disease / Problem *", value=p["disease"])
                phone = st.text_input("Phone number *", value=p["phone"])
            submitted = st.form_submit_button("Save Changes", type="primary", use_container_width=True)
            if submitted:
                error = valid_patient(name, age, gender, disease, phone)
                if error:
                    st.error(error)
                elif update_patient(p["id"], name, age, gender, disease, phone):
                    st.success("Patient details updated successfully.")
                    st.rerun()
                else:
                    st.error("Patient record could not be updated.")

elif page == "Delete Patient":
    header("Delete Patient Record", "Remove a patient record after confirming the selected patient.")
    if not patients:
        st.info("There are no patient records to delete.")
    else:
        options = {f'ID {p["id"]} — {p["name"]} | {p["disease"]}': p["id"] for p in patients}
        choice = st.selectbox("Select patient record", list(options.keys()))
        selected = get_patient(options[choice])
        st.warning(f"You selected **{selected['name']}** (Patient ID: {selected['id']}). This action cannot be undone.")
        confirm = st.checkbox("I confirm that I want to delete this patient record.")
        if st.button("Delete Patient", type="primary", disabled=not confirm):
            if delete_patient(selected["id"]):
                st.success("Patient record deleted successfully.")
                st.rerun()
            else:
                st.error("Patient record could not be deleted.")

st.markdown("---")
st.markdown('<p class="small-note">CarePoint Hospital Management System · BCA Project · Developed with Python, Streamlit and SQLite</p>', unsafe_allow_html=True)
