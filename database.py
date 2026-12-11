import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("hospital.db")

def connect():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                disease TEXT NOT NULL,
                phone TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

def add_patient(name, age, gender, disease, phone):
    with connect() as conn:
        cur = conn.execute(
            "INSERT INTO patients (name, age, gender, disease, phone) VALUES (?, ?, ?, ?, ?)",
            (name.strip(), int(age), gender, disease.strip(), phone.strip())
        )
        return cur.lastrowid

def get_patients():
    with connect() as conn:
        return [dict(row) for row in conn.execute(
            "SELECT id, name, age, gender, disease, phone, created_at FROM patients ORDER BY id DESC"
        ).fetchall()]

def search_patients(term):
    term = f"%{term.strip()}%"
    with connect() as conn:
        return [dict(row) for row in conn.execute("""
            SELECT id, name, age, gender, disease, phone, created_at
            FROM patients
            WHERE name LIKE ? OR disease LIKE ? OR phone LIKE ? OR CAST(id AS TEXT) LIKE ?
            ORDER BY id DESC
        """, (term, term, term, term)).fetchall()]

def update_patient(patient_id, name, age, gender, disease, phone):
    with connect() as conn:
        cur = conn.execute("""
            UPDATE patients SET name=?, age=?, gender=?, disease=?, phone=?
            WHERE id=?
        """, (name.strip(), int(age), gender, disease.strip(), phone.strip(), int(patient_id)))
        return cur.rowcount > 0

def delete_patient(patient_id):
    with connect() as conn:
        cur = conn.execute("DELETE FROM patients WHERE id=?", (int(patient_id),))
        return cur.rowcount > 0

def get_patient(patient_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM patients WHERE id=?", (int(patient_id),)).fetchone()
        return dict(row) if row else None
