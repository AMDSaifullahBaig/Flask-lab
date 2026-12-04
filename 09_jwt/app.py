from flask import Flask,render_template,jsonify
from datetime import timedelta
from flask_jwt_extended import (JWTManager,create_access_token,create_refresh_token,jwt_required,get_jwt_identity)
app=Flask(__name__)
app.config["JWT_SECRET_KEY"] = "change-this-to-a-long-random-secret"
app.config["JWT_ACCESS_TOKEN_EXPIRES"]=timedelta(minutes=15)
app.config["JWT_REFRESH_TOKEN_EXPIRES"]=timedelta(days=7)
DEMO_USER = {
    "id": 1,
    "name": "saif",
    "password": "demo123",
}
jwt = JWTManager(app)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/<string:name>/<string:password>",methods=["POST"])
def validate(name,password):
    if name != DEMO_USER["name"] or password != DEMO_USER["password"]:
        return jsonify({"message": "Invalid credentials"}), 401

    user_id = str(DEMO_USER["id"])
    access_token = create_access_token(identity=user_id)
    refresh_token = create_refresh_token(identity=user_id)

    return jsonify({
        "message": f"Hello {name}, you are logged in.",
        "access_token": access_token,
        "refresh_token": refresh_token,
    }), 200
@app.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    current_user = get_jwt_identity()
    return jsonify({
        "message": "Welcome to your tasks",
        "user_id": current_user,
        "tasks": ["Learn Flask", "Build an API"],
    }), 200
@app.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    current_user = get_jwt_identity()
    new_access_token = create_access_token(identity=current_user)
    return jsonify({"access_token": new_access_token}), 200
if __name__=="__main__":
    app.run(debug=True)