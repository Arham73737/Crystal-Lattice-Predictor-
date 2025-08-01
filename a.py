from flask import Flask, request, jsonify
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder

app = Flask(__name__)

# Load the dataset
dataset = pd.read_csv('M1FDA2.csv')

# Prepare the first stage classifier (Decision Tree)
X_first = dataset.iloc[0:1759, 5:12].values
y_first = dataset.iloc[0:1759, 13].values

# Scale the features
sc = StandardScaler()
X_first_scaled = sc.fit_transform(X_first)

# Train the first stage classifier
first_classifier = DecisionTreeClassifier(criterion='entropy', random_state=0)
first_classifier.fit(X_first_scaled, y_first)

# Prepare the second stage classifier (XGBoost)
df_second = dataset[dataset['Lattice Structure'] != 'No']
X_second = df_second.iloc[0:1759, 5:12].values
y_second = df_second.iloc[0:1759, 12].values

# Label encode the lattice structure
le = LabelEncoder()
y_second_encoded = le.fit_transform(y_second)

# Train test split for second stage
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X_second, y_second_encoded, test_size=0.2, random_state=0)

# Train XGBoost classifier
second_classifier = XGBClassifier()
second_classifier.fit(X_train, y_train)

@app.route('/predict', methods=['POST'])
def predict_lattice_structure():
    try:
        # Get input data from request
        data = request.json
        
        # Convert input to numpy array
        query = np.array([
            float(data['cat_radius']),
            float(data['an_radius']),
            float(data['for_attr']),
            float(data['elec']),
            float(data['valA']),
            float(data['valB']),
            float(data['ion'])
        ])
        
        # Reshape and scale
        query = query.reshape(1, -1)
        query_scaled = sc.transform(query)
        
        # First stage prediction (feasibility)
        first_prediction = first_classifier.predict(query_scaled)
        
        # If feasible, proceed to second stage
        if first_prediction[0] == 1:
            second_prediction = second_classifier.predict(query_scaled)
            lattice_type = le.inverse_transform(second_prediction)[0]
            return jsonify({
                'feasibility': 'Feasible',
                'lattice_type': lattice_type
            })
        else:
            return jsonify({
                'feasibility': 'Not Feasible',
                'lattice_type': 'N/A'
            })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)