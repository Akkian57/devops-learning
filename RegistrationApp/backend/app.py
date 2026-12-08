from flask import Flask, render_template, request
from dotenv import load_dotenv
import os
from pymongo import MongoClient

app = Flask(__name__)

load_dotenv()

@app.route("/register", methods = ['POST'])
def user_register():
    data = request.json
    print("In Backend App ")
    print(data)
    uri = os.getenv("MONGODB_URI")
    client = MongoClient(uri)
    #print(client.list_database_names())
    db = client["devops"]
    collection = db["users"]
    try:
        single_result = collection.insert_one(data)
        print("Inserted ID:", single_result.inserted_id)
        client.close()
    except Exception as e:
        raise Exception("The following error occurred: ", e)
    return "Success"


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8001, debug=True) 