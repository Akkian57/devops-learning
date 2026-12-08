from flask import Flask, render_template, request, jsonify
import json
import requests

app = Flask(__name__)

register_url = "http://127.0.0.1:8001"

@app.route("/")
def registrationForm():
    return render_template('index.html')
    
@app.route("/register", methods=["POST"])
def register():
    url = register_url + "/register"
    data = dict(request.form)
    error = None
    print (data)

    '''
    try:
        response = requests.post(url, json=data)
        print(response)
    except Exception as e:
        error = "Error! Data not submitted succesfully"
        print("Error! Data not submitted succesfully", e)
    '''
    
    response = requests.post(url, json=data)
    print(response)
    if response.ok:
        #return jsonify(data)
        return render_template("success.html")
    else:
        return render_template("index.html", 
                               error="User Not Registerd", 
                               #fullname=request.form.get("fullname", ""), 
                               #email=request.form.get("user_email", "")
                               )



if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000, debug=True) 