"""
flask --app app db init
flask --app app db migrate -m "Initial migration"
flask --app app db upgrade
"""
from flask import Flask,request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///student.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db=SQLAlchemy(app)
migrate=Migrate(app,db)
class Student(db.Model):
    student_id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(30),nullable=False)
@app.route("/")
def home():
    return "Welcome to home. Go to /student to insert student records"
@app.route("/student",methods=["POST"])
def add_records():
    try:
        data=request.get_json()
        if not data["name"] or not data["student_id"]:
            return {"message":"no valid details available"},400
        row=Student(name=data["name"],student_id=data["student_id"])
        db.session.add(row)
        db.session.commit()
        return {"message":"The data is successfully inserted"},201
    except IntegrityError:
        db.session.rollback()
        return {"message":"The db encountered Integrity error"},409
if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)