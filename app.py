from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from config import Config
from datetime import datetime

app = Flask(__name__)

# MongoDB Connection
client = MongoClient(Config.MONGO_URI)
db = client["college_db"]
collection = db["admissions"]

# Home Route - Show Form
@app.route("/")
def home():
    return render_template("admission_form.html")


# Store Admission Data
@app.route("/submit", methods=["POST"])
def submit_form():
    try:
        data = {
            "full_name": request.form.get("full_name"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone"),
            "gender": request.form.get("gender"),
            "course": request.form.get("course"),
            "address": request.form.get("address"),
            "marks_12th": float(request.form.get("marks")),
            "created_at": datetime.utcnow()
        }

        # Insert into MongoDB
        collection.insert_one(data)

        # Show success page
        return render_template("success.html")

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# View All Admissions
@app.route("/admissions", methods=["GET"])
def get_admissions():
    students = list(collection.find({}, {"_id": 0}))
    return jsonify(students)


if __name__ == "__main__":
    app.run(debug=True)