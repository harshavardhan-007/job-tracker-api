from pymongo import MongoClient

client = MongoClient("mongodb+srv://hank:free11$$AA@cluster0.cnnnf3r.mongodb.net/?appName=Cluster0")
db = client["job_tracker_db"]
jobs_collection = db["jobs"]

