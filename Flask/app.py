from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/api")
def get_json_data():
    with open("D:\\devops-learning\\Flask\\employee.json", "r") as file:
        data = json.load(file)
    return jsonify(data)
    

if __name__ == '__main__':
    app.run(debug=True) 