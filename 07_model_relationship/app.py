import os
from flask_sqlalchemy import SQLAlchemy
from flask import Flask,request
app=Flask(__name__,instance_path= os.path.dirname(os.path.abspath(__file__)))

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///students.db"
db=SQLAlchemy(app)
class Student(db.Model):
    name=db.Column(db.String(30),nullable=False)
    userid=db.Column(db.Integer,primary_key=True)
    department_id=db.Column(db.Integer,db.ForeignKey("department.department_id"),nullable=False)
    department=db.relationship("Department",back_populates="student")
class Department(db.Model):
    name=db.Column(db.String(30),nullable=False)
    department_id=db.Column(db.Integer,primary_key=True)
    student=db.relationship("Student",back_populates="department")
@app.route("/")
def home():
    return "Go to /student"

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)