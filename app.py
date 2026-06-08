import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'zetech_secret_key' # Required for user feedback alerts

# Database initialization function
def init_db():
    conn = sqlite3.connect('reports.db')
    cursor = conn.cursor()
    # Create a simple table to store identity theft incidents
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            victim_name TEXT NOT NULL,
            id_number TEXT NOT NULL,
            theft_type TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT DEFAULT 'Pending Review'
        )
    ''')
    conn.commit()
    conn.close()

# 1. Homepage Route
@app.route('/')
def index():
    return render_template('index.html')

# 2. Incident Reporting Route (Form submission)
@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        # Get data directly from the HTML form fields
        name = request.form['victim_name']
        national_id = request.form['id_number']
        theft_type = request.form['theft_type']
        details = request.form['description']
        
        # Save records securely into SQLite
        conn = sqlite3.connect('reports.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO incidents (victim_name, id_number, theft_type, description)
            VALUES (?, ?, ?, ?)
        ''', (name, national_id, theft_type, details))
        conn.commit()
        conn.close()
        
        flash('Report filed successfully! Case is under review.')
        return redirect(url_for('dashboard'))
        
    return render_template('report.html')

# 3. Incident Dashboard Tracking Route
@app.route('/dashboard')
def dashboard():
    conn = sqlite3.connect('reports.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM incidents ORDER BY id DESC')
    all_incidents = cursor.fetchall()
    conn.close()
    return render_template('dashboard.html', incidents=all_incidents)

if __name__ == '__main__':
    init_db() # Create database tables before starting the web app
    app.run(debug=True)

