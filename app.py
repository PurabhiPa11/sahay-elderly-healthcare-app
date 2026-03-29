from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import mysql.connector
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'sahay_project_2026'

db_config = {
    'host': 'localhost',
    'user': 'root',       
    'password': 'S@lut1ons',
    'database': 'care_connect'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE (email=%s OR username=%s) AND password=%s", (email, email, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        if user:
            session['user_id'] = user['id']
            session['role'] = user['role']
            session['user_name'] = user['full_name'] or user['username']
            return redirect(url_for('guardian_dashboard' if user['role'] == 'guardian' else 'patient_dashboard'))
        return render_template('login.html', error="Invalid Credentials")
    return render_template('login.html')

@app.route('/guardian/dashboard')
def guardian_dashboard():
    if 'role' not in session or session['role'] != 'guardian':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Search for a patient linked to THIS guardian
    cursor.execute("SELECT * FROM users WHERE linked_user_id = %s", (session['user_id'],))
    patient = cursor.fetchone()
    
    data = {'user_name': session.get('user_name'), 'has_patient': False}
    
    if patient:
        data.update({
            'has_patient': True,
            'patient_name': patient['full_name'],
            'patient_id': patient['id'],
            'patient_username': patient['username'],
            'patient_password': patient['password']
        })
        # Fetch status logs
        cursor.execute("SELECT * FROM medicines WHERE user_id = %s", (patient['id'],))
        data['medicines'] = cursor.fetchall()
        cursor.execute("SELECT * FROM appointments WHERE user_id = %s ORDER BY appointment_date", (patient['id'],))
        data['appointments'] = cursor.fetchall()
        cursor.execute("SELECT * FROM emergency_logs WHERE user_id = %s ORDER BY trigger_time DESC", (patient['id'],))
        data['sos_logs'] = cursor.fetchall()
        cursor.execute("SELECT * FROM wellbeing_logs WHERE user_id = %s AND DATE(status_time) = CURDATE()", (patient['id'],))
        data['wellbeing_logs'] = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('guardian_dashboard.html', data=data)

@app.route('/create_patient', methods=['POST'])
def create_patient():
    if 'user_id' not in session: return redirect(url_for('login'))
    name = request.form['patient_name']
    # Create a simple username like richal_p1
    user_id_gen = f"{name.split()[0].lower()}_p{session['user_id']}"
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password, role, full_name, linked_user_id) VALUES (%s, '123', 'old_person', %s, %s)", 
                   (user_id_gen, name, session['user_id']))
    conn.commit()
    conn.close()
    return redirect(url_for('guardian_dashboard'))

@app.route('/patient/dashboard')
def patient_dashboard():
    if 'role' not in session or session['role'] != 'old_person':
        return redirect(url_for('login'))
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM medicines WHERE user_id = %s", (session['user_id'],))
    meds = cursor.fetchall()
    cursor.execute("SELECT * FROM appointments WHERE user_id = %s ORDER BY appointment_date DESC", (session['user_id'],))
    apts = cursor.fetchall()
    cursor.execute("SELECT * FROM wellbeing_logs WHERE user_id = %s AND DATE(status_time) = CURDATE()", (session['user_id'],))
    ok = cursor.fetchone() is not None
    cursor.close()
    conn.close()
    return render_template('patient_dashboard.html', medicines=meds, appointments=apts, user_name=session.get('user_name'), checked_in=ok)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        conn = get_db_connection(); cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, email, password, role, full_name, mobile) VALUES (%s, %s, %s, 'guardian', %s, %s)", 
                       (request.form['email'], request.form['email'], request.form['password'], request.form['full_name'], request.form['mobile']))
        conn.commit(); conn.close()
        return redirect(url_for('login'))
    return render_template('signup.html')

# (Keep trigger_sos, trigger_wellbeing, take_medicine, add_medicine, add_appointment routes as they were)

@app.route('/trigger_wellbeing')
def trigger_wellbeing():
    conn = get_db_connection(); cursor = conn.cursor()
    cursor.execute("INSERT INTO wellbeing_logs (user_id) VALUES (%s)", (session['user_id'],))
    conn.commit(); conn.close()
    return jsonify({'status': 'success'})

@app.route('/trigger_sos')
def trigger_sos():
    conn = get_db_connection(); cursor = conn.cursor()
    cursor.execute("INSERT INTO emergency_logs (user_id) VALUES (%s)", (session['user_id'],))
    conn.commit(); conn.close()
    return jsonify({'status': 'success'})

@app.route('/take_medicine/<int:med_id>')
def take_medicine(med_id):
    conn = get_db_connection(); cursor = conn.cursor()
    cursor.execute("UPDATE medicines SET is_taken = TRUE, last_taken_at = NOW() WHERE id = %s", (med_id,))
    conn.commit(); conn.close()
    return redirect(url_for('patient_dashboard'))

@app.route('/add_medicine', methods=['POST'])
def add_medicine():
    conn = get_db_connection(); cursor = conn.cursor()
    cursor.execute("INSERT INTO medicines (user_id, name, dosage, time_of_day) VALUES (%s, %s, %s, %s)", 
                   (request.form['patient_id'], request.form['name'], request.form['dosage'], request.form['time_of_day']))
    conn.commit(); conn.close()
    return redirect(url_for('guardian_dashboard'))

@app.route('/add_appointment', methods=['POST'])
def add_appointment():
    conn = get_db_connection(); cursor = conn.cursor()
    cursor.execute("INSERT INTO appointments (user_id, hospital_name, doctor_name, appointment_date) VALUES (%s, %s, %s, %s)", 
                   (request.form['patient_id'], request.form['hospital'], request.form['doctor'], request.form['date_time'].replace('T', ' ')))
    conn.commit(); conn.close()
    return redirect(url_for('guardian_dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)