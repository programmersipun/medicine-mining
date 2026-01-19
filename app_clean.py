from flask import Flask, request, render_template, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import json
import re
from pathlib import Path

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///medicines.db'
db = SQLAlchemy(app)

MED_FILE = Path(__file__).parent / "medicines.json"
with open(MED_FILE, "r", encoding="utf-8", errors='ignore') as f:
    MEDS = json.load(f)

def extract_medicines(text):
    matches = []
    for med in MEDS:
        name = med['name'].lower()
        if re.search(r'\b' + re.escape(name) + r'\b', text.lower()):
            matches.append(med)
    return matches

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/extract', methods=['POST'])
def extract():
    print("Extract called")
    text = ''
    if 'text' in request.form and request.form['text'].strip():
        text = request.form['text']
    elif 'file' in request.files:
        f = request.files['file']
        try:
            text = f.read().decode('utf-8')
        except Exception:
            text = f.read().decode('latin-1', errors='ignore')
    else:
        data = request.get_json(silent=True) or {}
        text = data.get('text', '')

    try:
        medicines = extract_medicines(text)
        print(f"Medicines found: {medicines}")
        return jsonify({'medicines': medicines})
    except Exception as e:
        print(f"Error in extract: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)