# 🧪 Crystal Lattice Structure Predictor

A machine learning project with a simple frontend interface to predict whether a chemical compound can form a stable crystal lattice and identify its structure type (e.g., FCC, BCC, SC).

---

## 🔍 Highlights

- Takes inputs like valency, ionic radius, charge, and interatomic spacing
- Predicts lattice structure feasibility using trained ML models (SVM, Decision Tree)
- Includes an HTML/CSS/JS frontend to interact with the model visually
- Suitable for students and researchers exploring structural chemistry and ML

---

## 🌐 Frontend Interface

The project includes a lightweight UI to input compound properties and display predictions.

### UI Features:
- Clean input form for chemical attributes
- Result display: Lattice Feasibility and Type
- Fully static — no backend required for basic simulation

### Technologies:
- HTML5
- CSS3 (custom + responsive)
- Vanilla JavaScript

> _Note: For full prediction logic integration, you can connect the ML backend with Flask or serve predictions via local endpoints._

---

## 🤖 Machine Learning Backend

The core logic is built in Jupyter Notebook using Python and scikit-learn.

### ML Features:
- Input: valency, charge, ionic radii, electronegativity, etc.
- Output: Feasibility (Yes/No) + Lattice type (e.g., FCC, BCC, SC)
- Models: SVM, Decision Tree
- Visualizations: Confusion matrix, accuracy scores

### Technologies:
- Python
- pandas, scikit-learn, matplotlib
- Jupyter Notebook

---
