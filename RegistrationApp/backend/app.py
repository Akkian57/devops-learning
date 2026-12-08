from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from pymongo import MongoClient

app = Flask(__name__)

load_dotenv()
uri = os.getenv("MONGODB_URI")

@app.route("/register", methods = ['POST'])
def user_register():
    data = request.json
    print("In Backend App ")
    print(data)
    client = MongoClient(uri)
    #print(client.list_database_names())
    db = client["devops"]
    collection = db["users"]
    try:
        result = collection.insert_one(data)
        print("Inserted ID:", result.inserted_id)
        client.close()
        return "User Registerd"
    except Exception as e:
        raise Exception("The following error occurred: ", e)
        return 'User Not Registred'

@app.route("/fetch")
def fetch():
    client = MongoClient(uri)
    db = client["devops"]
    collection = db["users"]
  
    try:
        result = list(collection.find())
        
        for item in result:
            item.pop('_id', None)
            print(item)
        result = {
            'data' : result
        }
        client.close()
        return result
    except Exception as e:
        raise Exception("The following error occurred: ", e)
    return "Success"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8001, debug=True) 