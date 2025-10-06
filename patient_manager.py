from database import get_db_connection

class PatientManager:
    
    @staticmethod
    def add_patient(name, age, gender, contact, address, medical_history):
        conn = get_db_connection()
        c = conn.cursor()
        try:
            c.execute('''
                INSERT INTO patients (name, age, gender, contact, address, medical_history)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (name, age, gender, contact, address, medical_history))
            conn.commit()
            patient_id = c.lastrowid
            return patient_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def get_all_patients():
        conn = get_db_connection()
        try:
            patients = conn.execute('''
                SELECT * FROM patients 
                ORDER BY created_at DESC
            ''').fetchall()
            return patients
        finally:
            conn.close()
    
    @staticmethod
    def get_patient_by_id(patient_id):
        conn = get_db_connection()
        try:
            patient = conn.execute('''
                SELECT * FROM patients 
                WHERE id = ?
            ''', (patient_id,)).fetchone()
            return patient
        finally:
            conn.close()
    
    @staticmethod
    def search_patients(search_term):
        conn = get_db_connection()
        try:
            patients = conn.execute('''
                SELECT * FROM patients 
                WHERE name LIKE ? OR contact LIKE ? OR medical_history LIKE ?
                ORDER BY name
            ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%')).fetchall()
            return patients
        finally:
            conn.close()
    
    @staticmethod
    def update_patient(patient_id, name, age, gender, contact, address, medical_history):
        conn = get_db_connection()
        try:
            conn.execute('''
                UPDATE patients 
                SET name = ?, age = ?, gender = ?, contact = ?, address = ?, medical_history = ?
                WHERE id = ?
            ''', (name, age, gender, contact, address, medical_history, patient_id))
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def delete_patient(patient_id):
        conn = get_db_connection()
        try:
            # First delete related appointments
            conn.execute('DELETE FROM appointments WHERE patient_id = ?', (patient_id,))
            # Then delete patient
            conn.execute('DELETE FROM patients WHERE id = ?', (patient_id,))
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def get_patient_names():
        conn = get_db_connection()
        try:
            patients = conn.execute('''
                SELECT id, name FROM patients 
                ORDER BY name
            ''').fetchall()
            return patients
        finally:
            conn.close()
    
    # Appointment management methods
    @staticmethod
    def add_appointment(patient_id, appointment_date, purpose, notes):
        conn = get_db_connection()
        c = conn.cursor()
        try:
            c.execute('''
                INSERT INTO appointments (patient_id, appointment_date, purpose, notes)
                VALUES (?, ?, ?, ?)
            ''', (patient_id, appointment_date, purpose, notes))
            conn.commit()
            appointment_id = c.lastrowid
            return appointment_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def get_all_appointments():
        conn = get_db_connection()
        try:
            appointments = conn.execute('''
                SELECT a.*, p.name as patient_name 
                FROM appointments a 
                LEFT JOIN patients p ON a.patient_id = p.id 
                ORDER BY a.appointment_date DESC
            ''').fetchall()
            return appointments
        finally:
            conn.close()
    
    @staticmethod
    def get_appointments_by_patient(patient_id):
        conn = get_db_connection()
        try:
            appointments = conn.execute('''
                SELECT * FROM appointments 
                WHERE patient_id = ? 
                ORDER BY appointment_date DESC
            ''', (patient_id,)).fetchall()
            return appointments
        finally:
            conn.close()
    
    @staticmethod
    def delete_appointment(appointment_id):
        conn = get_db_connection()
        try:
            conn.execute('DELETE FROM appointments WHERE id = ?', (appointment_id,))
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()