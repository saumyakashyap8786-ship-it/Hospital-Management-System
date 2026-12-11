# CarePoint – Hospital Management System

A web-based academic project built with Python, Streamlit, Pandas and SQLite.

## Features
- Dashboard with patient count and recent records
- Add patient with basic validation
- View all patient records
- Search by patient name, ID, disease or phone
- Update patient details
- Delete patient records with confirmation
- Download records as CSV

## Run locally (Windows)
1. Install Python 3.10 or later.
2. Extract this ZIP folder.
3. Open Command Prompt in this folder.
4. Run: `py -m pip install -r requirements.txt`
5. Run: `py -m streamlit run app.py`
6. The website opens in your browser at `http://localhost:8501`.

You can also double-click `run_app.bat` after installing dependencies.

## Important
This version uses a local SQLite database (`hospital.db`). Data is saved on the computer/server where the app runs. To access it from anywhere, deploy the app to a hosting service and use persistent cloud storage/database. Do not enter real patient medical information into a public demo.

## Synopsis alignment
The implemented scope is patient record management: add, view, search, update and delete. Doctor management, appointments, billing and pharmacy are listed as possible future enhancements, not implemented modules.
