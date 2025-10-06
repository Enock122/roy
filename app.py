from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import init_db, check_db_exists
from patient_manager import PatientManager

app = Flask(__name__)
app.secret_key = 'patient_management_secret_key_2024'

# Initialize database on startup
with app.app_context():
    if not check_db_exists():
        init_db()
        print("Database initialized successfully!")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        try:
            name = request.form['name']
            age = int(request.form['age'])
            gender = request.form['gender']
            contact = request.form.get('contact', '')
            address = request.form.get('address', '')
            medical_history = request.form.get('medical_history', '')
            
            if name and age and gender:
                PatientManager.add_patient(name, age, gender, contact, address, medical_history)
                flash('Patient added successfully!', 'success')
                return redirect(url_for('view_patients'))
            else:
                flash('Please fill in all required fields!', 'error')
        except Exception as e:
            flash(f'Error adding patient: {str(e)}', 'error')
    
    return render_template('add_patient.html')

@app.route('/view_patients')
def view_patients():
    try:
        patients = PatientManager.get_all_patients()
        return render_template('view_patients.html', patients=patients)
    except Exception as e:
        flash(f'Error loading patients: {str(e)}', 'error')
        return render_template('view_patients.html', patients=[])

@app.route('/search_patient', methods=['GET', 'POST'])
def search_patient():
    patients = []
    if request.method == 'POST':
        try:
            search_term = request.form['search_term']
            if search_term.strip():
                patients = PatientManager.search_patients(search_term.strip())
        except Exception as e:
            flash(f'Error searching patients: {str(e)}', 'error')
    
    return render_template('search_patient.html', patients=patients)

@app.route('/edit_patient/<int:patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    try:
        patient = PatientManager.get_patient_by_id(patient_id)
        
        if not patient:
            flash('Patient not found!', 'error')
            return redirect(url_for('view_patients'))
        
        if request.method == 'POST':
            name = request.form['name']
            age = int(request.form['age'])
            gender = request.form['gender']
            contact = request.form.get('contact', '')
            address = request.form.get('address', '')
            medical_history = request.form.get('medical_history', '')
            
            PatientManager.update_patient(patient_id, name, age, gender, contact, address, medical_history)
            flash('Patient updated successfully!', 'success')
            return redirect(url_for('view_patients'))
        
        return render_template('edit_patient.html', patient=patient)
    
    except Exception as e:
        flash(f'Error editing patient: {str(e)}', 'error')
        return redirect(url_for('view_patients'))

@app.route('/delete_patient/<int:patient_id>', methods=['GET', 'POST'])
def delete_patient(patient_id):
    try:
        patient = PatientManager.get_patient_by_id(patient_id)
        
        if not patient:
            flash('Patient not found!', 'error')
            return redirect(url_for('view_patients'))
        
        if request.method == 'POST':
            PatientManager.delete_patient(patient_id)
            flash('Patient deleted successfully!', 'success')
            return redirect(url_for('view_patients'))
        
        return render_template('confirm_delete.html', patient=patient)
    
    except Exception as e:
        flash(f'Error deleting patient: {str(e)}', 'error')
        return redirect(url_for('view_patients'))

@app.route('/appointments', methods=['GET', 'POST'])
def appointments():
    try:
        if request.method == 'POST':
            patient_id = request.form['patient_id']
            appointment_date = request.form['appointment_date']
            purpose = request.form['purpose']
            notes = request.form.get('notes', '')
            
            if patient_id and appointment_date and purpose:
                PatientManager.add_appointment(patient_id, appointment_date, purpose, notes)
                flash('Appointment scheduled successfully!', 'success')
                return redirect(url_for('appointments'))
            else:
                flash('Please fill in all required fields!', 'error')
        
        appointments_list = PatientManager.get_all_appointments()
        patients = PatientManager.get_patient_names()
        return render_template('appointments.html', 
                             appointments=appointments_list, 
                             patients=patients)
    
    except Exception as e:
        flash(f'Error managing appointments: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/print_names')
def print_names():
    try:
        patients = PatientManager.get_patient_names()
        return render_template('print_names.html', patients=patients)
    except Exception as e:
        flash(f'Error loading patient names: {str(e)}', 'error')
        return render_template('print_names.html', patients=[])

@app.route('/search_names', methods=['GET', 'POST'])
def search_names():
    patients = []
    if request.method == 'POST':
        try:
            search_term = request.form['search_term']
            if search_term.strip():
                patients = PatientManager.search_patients(search_term.strip())
        except Exception as e:
            flash(f'Error searching patients: {str(e)}', 'error')
    
    return render_template('search_names.html', patients=patients)

@app.route('/reset_db')
def reset_database():
    """Route to reset database (for development only)"""
    try:
        init_db()
        flash('Database reset successfully!', 'success')
    except Exception as e:
        flash(f'Error resetting database: {str(e)}', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)