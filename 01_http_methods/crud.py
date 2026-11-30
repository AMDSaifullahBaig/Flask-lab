from flask import Flask,request
app=Flask(__name__)
records={
    1:"Bob",
    2:"Tony",
    3:"Clint",
    4:"Bruce",
    5:"Peter",
}
@app.route("/")
def home():
    return "Welcome to the Home page"
@app.route("/student/<int:id>",methods=["GET","PUT","DELETE"])
def student(id):
    if request.method=="GET":
        if id not in records:
            return {"message":"Student record not found"},404
        return {"Student name":records[id],"Student id":id}
    if request.method=="PUT":
        data=request.get_json(silent=True)or{}
        name=data.get("name")
        if not name:
            return {"message":"Student name is required"},400
        if id in records:
            records[id]=name
            return {"message":"Student record is updated"},200
        else:
            return {"message":"Student record not found"},404
    if request.method=="DELETE":
        if id in records:
            del records[id]
            return {"message":f"Student id {id} record is deleted"},200
        else:
            return {"message":f"Student id {id} record not found"},404
@app.route("/student",methods=["POST","GET"])
def add_student():
        if request.method=="POST":    
            data=request.get_json(silent=True)or{}
            name=data.get("name")
            if not name:
                return {"message":"Student name is required for post"},400
            if name in records.values():
                return {"message":"Student already exists"},409
            id=max(records.keys())+1 if records else 1
            records[id]=name
            return {"message":"Student record is created","Student id": id,"Student name":name},201
        if request.method=="GET":
            return {"studeents":records}
if __name__=="__main__":
    app.run(debug=True)