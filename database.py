import sqlite3
import os

def init_db():
    """Initialize database with proper schema"""
    conn = sqlite3.connect('patients.db')
    c = conn.cursor()
    
    # Drop existing tables if they exist (clean start)
    c.execute('DROP TABLE IF EXISTS appointments')
    c.execute('DROP TABLE IF EXISTS patients')
    
    # Patients table
    c.execute('''
        CREATE TABLE patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            contact TEXT,
            address TEXT,
            medical_history TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Appointments table with all required columns
    c.execute('''
        CREATE TABLE appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            appointment_date TEXT NOT NULL,
            purpose TEXT NOT NULL,
            status TEXT DEFAULT 'Scheduled',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection with row factory"""
    conn = sqlite3.connect('patients.db')
    conn.row_factory = sqlite3.Row
    return conn

def check_db_exists():
    """Check if database exists and has required tables"""
    if not os.path.exists('patients.db'):
        return False
    
    conn = get_db_connection()
    c = conn.cursor()
    
    try:
        # Check if patients table exists and has data
        c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='patients'")
        patients_table = c.fetchone()
        
        c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='appointments'")
        appointments_table = c.fetchone()
        
        return patients_table is not None and appointments_table is not None
    finally:
        conn.close()