from flask import Flask,request
app=Flask(__name__)
@app.route("/")
def home():
    return "Welcome to the Home page!"
@app.route("/about",methods=["GET","POST"])
def about():
    if request.method=="GET":
        return {"message":"Message received"}
    if request.method=="POST":
        return {"message":"Message posted"},201
@app.route("/student",methods=["GET","POST"])
def student():
    if request.method == "GET":
        return {"students": ["Saif", "Alex"]}
    if request.method=="POST":
        data=request.get_json(silent=True) or {}
        name=data.get("name")
        return {"message":"Student data posted","data":name},201
@app.route("/student/<int:id>",methods=["GET","PUT"])
def get_by_id(id):
    if request.method=="GET":
        return {"student":f"Student id is {id}"}
    if request.method=="PUT":
        data=request.get_json(silent=True) or {}
        name=data.get("name")
        return {"message":f"Student id {id} updated","data":name},201
if __name__=="__main__":
    app.run(debug=True)