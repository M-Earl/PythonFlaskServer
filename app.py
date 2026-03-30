from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
db = SQLAlchemy(app)

class QuestionAnswer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(500), nullable=False)
    answer = db.Column(db.String(500), nullable=False)

@app.route('/')
def home():
    pairs = QuestionAnswer.query.all()
    output = "\n".join([f"{qa.question} -> {qa.answer}" for qa in pairs])
    return output or "No questions yet."

@app.route('/hello/<name>')
def hello(name):
    return f"Hello, {name}!"

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # creates the table if it doesn't exist
    app.run(debug=True)