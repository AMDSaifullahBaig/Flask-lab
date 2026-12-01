from flask import Flask,abort
app=Flask(__name__)
@app.route("/")
def home():
    return "Welcome to the home page.Use 0 to test error handler"
@app.route("/<int:number>")
def aborting(number):
    if number==0:
        abort(404)
    else:
        return "Use 0 to test error handler"
@app.errorhandler(404)
def not_found_error(error):
    return "Page Not Found. 404 code is in effect", 404
if __name__=="__main__":
    app.run(debug=True)