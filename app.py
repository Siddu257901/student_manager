from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

client = MongoClient("mongodb://127.0.0.1:27017")
db = client["student_db"]
collection = db["students"]

@app.route("/")
def index():
    students = list(collection.find())
    return render_template("index.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]

        collection.insert_one({
            "name": name,
            "age": age,
            "course": course
        })

        return redirect("/")
    return render_template("add.html")

@app.route("/delete/<id>")
def delete(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect("/")

@app.route("/edit/<id>", methods=["GET", "POST"])
def edit(id):
    student = collection.find_one({"_id": ObjectId(id)})

    if request.method == "POST":
        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "name": request.form["name"],
                "age": request.form["age"],
                "course": request.form["course"]
            }}
        )
        return redirect("/")

    return render_template("edit.html", student=student)

if __name__ == "__main__":
    app.run(debug=True)