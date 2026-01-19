from flask import Flask, request, render_template, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
# from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import json
import re
from pathlib import Path
# from fuzzywuzzy import fuzz
# import spacy
# import scispacy
# from scispacy.linking import EntityLinker
# import pandas as pd
# import plotly.express as px
# import plotly.utils

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///medicines.db'
db = SQLAlchemy(app)
# login_manager = LoginManager(app)
# login_manager.login_view = 'login'

# Load spaCy model - commented out
# nlp = spacy.load("en_core_web_sm")

MED_FILE = Path(__file__).parent / "medicines.json"
with open(MED_FILE, "r", encoding="utf-8", errors='ignore') as f:
    MEDS = json.load(f)

# User model - commented out
# class User(UserMixin, db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(150), unique=True, nullable=False)
#     password = db.Column(db.String(150), nullable=False)

# Query model - commented out
# class Query(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     text = db.Column(db.Text, nullable=False)
#     results = db.Column(db.Text, nullable=False)
#     total_risk = db.Column(db.Float, nullable=False)

# @login_manager.user_loader
# def load_user(user_id):
#     return User.query.get(int(user_id))

def extract_medicines(text):
    matches = []
    for med in MEDS:
        name = med['name'].lower()
        if re.search(r'\b' + re.escape(name) + r'\b', text.lower()):
            matches.append(med)
    # Fuzzy matching removed for simplicity
    # if fuzz.ratio(name, text.lower()) > 80:
    #     matches.append(med)
    # Remove duplicates - commented out for simplicity
    # seen = set()
    # unique_matches = []
    # for m in matches:
    #     key = (m['name'], m['composition'], m['risk_description'])
    #     if key not in seen:
    #         seen.add(key)
    #         unique_matches.append(m)
    # return unique_matches
    return matches

@app.route('/')
def index():
    return render_template('index.html')

# Auth routes commented out
# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     ...

# @app.route('/logout')
# @login_required
# def logout():
#     ...

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     ...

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
    
    # Save to DB - commented out for testing
    # query = Query(user_id=current_user.id, text=text, results=json.dumps(medicines), total_risk=total_risk)
    # db.session.add(query)
    # db.session.commit()
    
    # Generate chart - commented out for testing
    # chart = None
    # try:
    #     if medicines:
    #         df = pd.DataFrame(medicines)
    #         fig = px.bar(df, x='name', y='risk_score', title='Risk Scores of Extracted Medicines')
    #         chart = plotly.utils.PlotlyJSONEncoder().encode(fig)
    # except Exception as e:
    #     print(f"Chart error: {e}")
    #     chart = None
    
    return jsonify({'medicines': medicines, 'total_risk': total_risk})

# @app.route('/history')
# def history():
#     queries = Query.query.filter_by(user_id=current_user.id).all()
#     return render_template('history.html', queries=queries)

if __name__ == '__main__':
    # with app.app_context():
    #     db.create_all()
    app.run(host='127.0.0.1', port=5000, debug=True)
