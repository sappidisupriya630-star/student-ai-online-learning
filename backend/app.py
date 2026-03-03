from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, Student
from recommendation import generate_recommendation

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
@app.route("/")
def home():
    return "AI Learning Platform Backend is Running 🚀"    


@app.route("/submit", methods=["POST"])
def submit():
    data = request.json

    student = Student(
        name=data.get("name"),
        grade=data.get("grade"),
        subject=data.get("subject"),
        goal=data.get("goal"),
        preference=data.get("preference"),
        level=data.get("level"),
        feedback=data.get("feedback")
    )

    db.session.add(student)
    db.session.commit()

    recommendation = generate_recommendation(data)

    print("DEBUG RESPONSE:", recommendation)
    return jsonify(recommendation)

if __name__ == "__main__":
    app.run(debug=True) 