from flask import Flask, render_template, request
import os
from dotenv import load_dotenv

app = Flask(__name__)

@app.route("/register", methods = ['POST'])
def user_register():
    data = request.json
    print("In Backend App ")
    print(data)

    print("Playing with .env")
    load_dotenv()
    print(os.getenv("MONGO_URL"))
    
    return "Success"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8001, debug=True) 