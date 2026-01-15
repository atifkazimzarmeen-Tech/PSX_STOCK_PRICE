from flask import Flask, request, render_template
import joblib
import pandas as pd

app = Flask(__name__)

# Load saved model & imputer
model = joblib.load("psx_rf_model.pkl")
imputer = joblib.load("psx_imputer.pkl")

# Replace with your actual feature names (or use model.feature_names_in_ if available)
FEATURE_COLUMNS = ['Open', 'High', 'Low', 'Close', 'Volume']  # ← FILL THIS: e.g. ['Open', 'High', 'Low', 'Close', 'Volume', 'MA_5', ...]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            data = {col: float(request.form[col]) for col in FEATURE_COLUMNS}
            df = pd.DataFrame([data])
            X = imputer.transform(df[FEATURE_COLUMNS])
            prob = model.predict_proba(X)[0][1]
            pred = 1 if prob >= 0.58 else 0  # your threshold

            return render_template("index.html",
                                 features=FEATURE_COLUMNS,
                                 prediction=pred,
                                 prob_up=prob)
        except Exception as e:
            return f"Error: {str(e)}"

    return render_template("index.html", features=FEATURE_COLUMNS, prediction=None)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)