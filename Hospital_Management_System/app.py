from flask import Flask, render_template, request, redirect, session
from db import connect_db

# ================== APP SETUP ==================
app = Flask(__name__)
app.secret_key = "hospital_secret_key"


# ================== LOGIN PAGE ==================
@app.route('/')
def home():
    return render_template('login.html')


# ================== SIGNUP PAGE ==================
@app.route('/signup')
def signup():
    return render_template('signup.html')


# ================== REGISTER USER ==================
@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    conn = connect_db()
    cursor = conn.cursor()

    # check if user exists
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    existing = cursor.fetchone()

    if existing:
        return "❌ Username already exists. Try another."

    # insert user
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, password)
    )
    conn.commit()

    return redirect('/')


# ================== LOGIN FUNCTION ==================
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    user = cursor.fetchone()

    if user:
        session['user'] = username
        return redirect('/dashboard')
    else:
        return "❌ Invalid Login"


# ================== DASHBOARD ==================
@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html')
    else:
        return redirect('/')


# ================== PATIENT ==================
@app.route('/patients')
def patients():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()
    return render_template('patient.html', patients=data)


@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    disease = request.form['disease']

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO patients (name, age, disease) VALUES (%s, %s, %s)",
        (name, age, disease)
    )
    conn.commit()

    return redirect('/patients')


# ================== DOCTOR ==================
@app.route('/doctors')
def doctors():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM doctors")
    data = cursor.fetchall()
    return render_template('doctor.html', doctors=data)


@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    name = request.form['name']
    spec = request.form['spec']

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO doctors (name, specialization) VALUES (%s, %s)",
        (name, spec)
    )
    conn.commit()

    return redirect('/doctors')


# ================== APPOINTMENTS ==================
@app.route('/appointments')
def appointments():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments")
    data = cursor.fetchall()
    return render_template('appointment.html', appointments=data)


@app.route('/book', methods=['POST'])
def book():
    patient = request.form['patient']
    doctor = request.form['doctor']
    date = request.form['date']

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO appointments (patient_name, doctor_name, date) VALUES (%s, %s, %s)",
        (patient, doctor, date)
    )
    conn.commit()

    return redirect('/appointments')


# ================== BILLING ==================
@app.route('/billing')
def billing():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM billing")
    data = cursor.fetchall()
    return render_template('billing.html', billing=data)


@app.route('/add_bill', methods=['POST'])
def add_bill():
    name = request.form['name']
    amount = request.form['amount']

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO billing (patient_name, amount) VALUES (%s, %s)",
        (name, amount)
    )
    conn.commit()

    return redirect('/billing')


# ================== PHARMACY ==================
@app.route('/pharmacy')
def pharmacy():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pharmacy")
    data = cursor.fetchall()
    return render_template('pharmacy.html', pharmacy=data)


@app.route('/add_medicine', methods=['POST'])
def add_medicine():
    name = request.form['name']
    price = request.form['price']

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO pharmacy (medicine_name, price) VALUES (%s, %s)",
        (name, price)
    )
    conn.commit()

    return redirect('/pharmacy')


# ================== LAB ==================
@app.route('/lab')
def lab():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM lab")
    data = cursor.fetchall()
    return render_template('lab.html', lab=data)


@app.route('/add_test', methods=['POST'])
def add_test():
    name = request.form['name']
    result = request.form['result']

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO lab (test_name, result) VALUES (%s, %s)",
        (name, result)
    )
    conn.commit()

    return redirect('/lab')


# ================== LOGOUT ==================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


# ================== RUN APP ==================
if __name__ == '__main__':
    app.run(debug=True)