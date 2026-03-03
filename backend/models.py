from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# -------------------------
# Student Table
# -------------------------
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    grade = db.Column(db.String(20))
    subject = db.Column(db.String(50))
    goal = db.Column(db.String(100))
    preference = db.Column(db.String(50))
    level = db.Column(db.String(50))
    feedback = db.Column(db.String(200))


# -------------------------
# Video Table
# -------------------------
class Video(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.String(500))
    filename = db.Column(db.String(200))
    likes = db.Column(db.Integer, default=0)
    dislikes = db.Column(db.Integer, default=0)


# -------------------------
# Comment Table
# -------------------------
class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    video_id = db.Column(db.Integer, db.ForeignKey('video.id'))
    student_name = db.Column(db.String(100))
    content = db.Column(db.String(500))