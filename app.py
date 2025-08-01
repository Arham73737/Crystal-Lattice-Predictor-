import pickle
import numpy as np  # ✅ Added
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Load the trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def index():
    return render_template("index.html")

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    data1 = float(request.form['cationic-radius'])  
    data2 = float(request.form['anionic-radius'])
    data3 = float(request.form['force-attraction'])
    data4 = float(request.form['electronegativity'])
    data5 = float(request.form['valency-a'])  
    data6 = float(request.form['valency-b']) 
    data7 = float(request.form['ionic-ratio'])  
    
    arr = np.array([[data1, data2, data3, data4, data5, data6, data7]])
    prediction = model.predict(arr)  # ✅ Added

    return jsonify({"prediction": int(prediction[0])})

if __name__ == "__main__":
    app.run(debug=True)
