from flask import Flask, render_template, request, redirect, session
import csv
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey'

CSV_FILE = 'clients.csv'

# Helper: read clients from CSV
def load_clients():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, newline='') as file:
        reader = csv.DictReader(file)
        return list(reader)

# Helper: write client to CSV
def save_client(client):
    file_exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, mode='a', newline='') as file:
        fieldnames = ['name', 'address', 'phone']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(client)

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    client = {
        'name': request.form['name'],
        'address': request.form['address'],
        'phone': request.form['phone']
    }
    save_client(client)
    return redirect('/')

@app.route('/admin-login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == 'admin123':
            session['logged_in'] = True
            return redirect('/dashboard')
        else:
            return render_template('login.html', error='Invalid username or password')
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect('/admin-login')
    clients = load_clients()
    return render_template('dashboard.html', clients=clients)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect('/')
    
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
