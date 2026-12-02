from flask import Flask,render_template
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/<string:name>/<int:age>",methods=["POST"])
def greet(name,age):
    type="major" if age<18 else "minor"
    return {
        "name":name,
        "age":age,
        "type":type,
        "message":f"Hello {name},you are {age} years old ({type})."}
if __name__=="__main__":
    app.run(debug=True)