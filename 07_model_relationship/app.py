import os
from flask_sqlalchemy import SQLAlchemy
from flask import Flask,request
app=Flask(__name__,instance_path= os.path.dirname(os.path.abspath(__file__)))

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///students.db"
db=SQLAlchemy(app)
class Department(db.Model):
    name=db.Column(db.String(30),nullable=False)
    department_id=db.Column(db.Integer,primary_key=True)
    student=db.relationship("Student",back_populates="department")
class Student(db.Model):
    name=db.Column(db.String(30),nullable=False)
    userid=db.Column(db.Integer,primary_key=True)
    department_id=db.Column(db.Integer,db.ForeignKey("department.department_id"),nullable=False)
    department=db.relationship("Department",back_populates="student")
def seed_data():
    if Department.query.first() is not None:
        return
    cs = Department(name="Computer Science")
    ee = Department(name="Electrical Engineering")
    db.session.add_all([
        cs, ee,
        Student(userid=101, name="Alice",   department=cs),
        Student(userid=102, name="Bob",     department=cs),
        Student(userid=103, name="Charlie", department=ee),
    ])
    db.session.commit()
    print("Seeded default records.")
@app.route("/")
def home():
    return "Go to /student"
@app.route("/student")
def list_students():
    students = Student.query.all()
    return "-----".join(f"{s.userid} - {s.name} ({s.department.name})" for s in students) or "No students"
if __name__=="__main__":
    with app.app_context():
        db.create_all()
        seed_data()
    app.run(debug=True)