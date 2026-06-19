from flask import Blueprint,request,jsonify
from bson import ObjectId
from config import jobs_collection

jobs_bp = Blueprint("jobs",__name__)

@jobs_bp.route("/jobs",methods = ["GET","POST"])
def handle_jobs():
    if request.method == "GET":
        jobs = list(jobs_collection.find())
        for job in jobs:
            job["_id"] = str(job["_id"])
        return jsonify(jobs)

    elif request.method == "POST":
        data = request.get_json()
        if "company" not in data or "role" not in data:
            return jsonify({"error":"Company or Role is Missing"}), 400
        result = jobs_collection.insert_one(data)
        data["_id"] = str(result.inserted_id)
        return jsonify(data)

@jobs_bp.route("/jobs/<id>",methods = ["PUT"])
def update_job(id):
    data = request.get_json()
    result = jobs_collection.update_one(
        {"_id":ObjectId(id)},
        {"$set":data}
    )
    if result.matched_count == 0:
        return jsonify({"error":"No Match Found Bro"}),404
    data = jobs_collection.find_one(
        {"_id":ObjectId(id)}
    )
    data["_id"] = str(data["_id"])
    return jsonify(data)

@jobs_bp.route("/jobs/<id>",methods = ["DELETE"])
def delete_job(id):
    result = jobs_collection.delete_one(
        {"_id":ObjectId(id)}
    )
    if result.deleted_count == 0:
        return jsonify({"error":"Job not deleted"}),404
    return jsonify({"message":"Job deleted Successfully"})

@jobs_bp.route("/jobs/<id>",methods = ["GET"])
def get_single_job(id):
    data = jobs_collection.find_one(
        {"_id":ObjectId(id)}
    )
    if data is None:
        return jsonify({"error":"There is no data With that id"}), 404
    data["_id"] = str(data["_id"])
    return jsonify(data)
