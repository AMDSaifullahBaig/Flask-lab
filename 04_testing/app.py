from flask import Flask,abort
app=Flask(__name__)
@app.route("/")
def home():
    return "Home here!. Use /page to go to next page"
@app.route("/page/<int:id>")
def page(id):
    if id==0:
        abort(404)
    return f"This is page {id}"
if __name__=="__main__":
    app.run(debug=True)