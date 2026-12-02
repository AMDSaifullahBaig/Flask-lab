from flask import request
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
CORS(app)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app)
class Student(db.Model):
    userid=db.Column("id",db.Integer,primary_key=True)
    name=db.Column(db.String(50),nullable=False)
    age=db.Column(db.Integer(),nullable=False)
with app.app_context():
    db.create_all()
@app.route("/")
def home():
    return "Welcome"
@app.route("/register",methods=["POST"],strict_slashes=False)
def register():
    data=request.get_json()
    if not data:
        return {"message":"Request body must be valid JSON"},400

    try:
        userid=data["id"]
        name=data["name"]
        age=data["age"]
    except KeyError:
        return {"message":"id, name, and age are required"},400

    row=Student(userid=userid,name=name,age=age)
    db.session.add(row)
    db.session.commit()
    return {"message":"Record successfully recorded","id":userid,"name":name},201
@app.route("/display",methods=["GET"])
def display():
    records=[]
    students=Student.query.all()
    for i in students:
        records.append({"id":i.userid,"name":i.name,"age":i.age})
    return records
@app.route("/display/<int:i>",methods=["GET"])
def display_selected(i):
    student=db.session.get(Student,i)
    if student is None:
        return {"message":"Record not found"},404
    return {"id":student.userid,"name":student.name,"age":student.age}
@app.route("/display/<string:name>")
def display_filered_name(name):
    students=Student.query.filter_by(name=name).all()
    records=[{"id":student.userid,"name":student.name,"age":student.age} for student in students]
    return records
if __name__=="__main__":
    app.run(debug=True) 