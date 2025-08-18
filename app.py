from flask import Flask, request, render_template_string, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///grpmills_db.sqlite3')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)

@app.route('/')
def home():
    return 'Welcome to GRPMills Web App!'

@app.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        name = request.form.get('name', '').replace('<', '&lt;').replace('>', '&gt;')
        email = request.form.get('email', '').replace('<', '&lt;').replace('>', '&gt;')
        new_customer = Customer(name=name, email=email)
        try:
            db.session.add(new_customer)
            db.session.commit()
            return redirect(url_for('home'))
        except Exception as e:
            return f"Error: {str(e)}"

    form_html = '''
    <h2>Add Customer</h2>
    <form method="post">
        Name: <input type="text" name="name" required><br>
        Email: <input type="email" name="email" required><br>
        <input type="submit" value="Add Customer">
    </form>
    '''
    return render_template_string(form_html)

@app.after_request
def set_security_headers(response):
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response

if __name__ == '__main__':
    db.create_all()
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
