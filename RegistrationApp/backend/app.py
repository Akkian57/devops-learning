from flask import Flask, render_template, request
import json

app = Flask(__name__)

@app.route("/register", methods = ['POST'])
def user_register():
    data = request.json
    print("In Backend App ")
    print(data)
    return "Success"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8001, debug=True) 