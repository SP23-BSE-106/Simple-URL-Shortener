from flask import Flask, request, jsonify, redirect, render_template
from flask_sqlalchemy import SQLAlchemy
import random
import string


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///urls.db'
db = SQLAlchemy(app)

class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    short_code = db.Column(db.String(10), unique=True, nullable=False)
    long_url = db.Column(db.String(500), nullable=False)

with app.app_context():
    db.create_all()

def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten():
    if request.is_json:
        data = request.get_json()
        long_url = data['url']
    else:
        long_url = request.form['url']
    
    short_code = generate_short_code()
    while URL.query.filter_by(short_code=short_code).first():
        short_code = generate_short_code()
    
    new_url = URL(short_code=short_code, long_url=long_url)
    db.session.add(new_url)
    db.session.commit()
    
    short_url = f'http://localhost:5000/{short_code}'
    if request.is_json:
        return jsonify({'short_url': short_url})
    else:
        return render_template('result.html', short_url=short_url)

@app.route('/<short_code>')
def redirect_to_url(short_code):
    url = URL.query.filter_by(short_code=short_code).first()
    if url:
        return redirect(url.long_url)
    return 'URL not found', 404

if __name__ == '__main__':
    app.run(debug=True)