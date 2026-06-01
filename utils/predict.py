from pathlib import Path
import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "heart_model.joblib"

model = joblib.load(MODEL_PATH)

FEATURE_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak",
    "slope", "ca", "thal"
]

# In this dataset:
# 0 = Heart Disease
# 1 = No Heart Disease
DISEASE_CLASS = 0


def prepare_input(user_data: dict) -> pd.DataFrame:
    missing = [col for col in FEATURE_COLUMNS if col not in user_data]
    if missing:
        raise ValueError(f"Missing features: {missing}")

    ordered_values = [[user_data[col] for col in FEATURE_COLUMNS]]
    return pd.DataFrame(ordered_values, columns=FEATURE_COLUMNS)


def get_risk_label(prob: float) -> str:
    if prob >= 0.70:
        return "High Risk"
    elif prob >= 0.40:
        return "Medium Risk"
    else:
        return "Low Risk"


def generate_explanation(user_data: dict, risk_label: str, probability: float) -> tuple[str, str]:
    reasons = []

    if user_data["age"] >= 55:
        reasons.append("age is in a higher-risk range")
    if user_data["trestbps"] >= 140:
        reasons.append("resting blood pressure is elevated")
    if user_data["chol"] >= 240:
        reasons.append("cholesterol level is high")
    if user_data["thalach"] < 120:
        reasons.append("maximum heart rate achieved is low")
    if user_data["exang"] == 1:
        reasons.append("exercise-induced angina is present")
    if user_data["oldpeak"] >= 2.0:
        reasons.append("oldpeak value suggests stress-related changes")
    if user_data["ca"] >= 2:
        reasons.append("number of major vessels indicates possible blockage")

    if reasons:
        reason_text = "The prediction may be influenced by: " + ", ".join(reasons) + "."
    else:
        reason_text = "The entered values do not strongly indicate major heart disease risk factors."

    prob_pct = round(probability * 100, 2)

    if risk_label == "High Risk":
        explanation = (
            f"The model predicts a high risk of heart disease. {reason_text} "
            f"The estimated probability is {prob_pct}%."
        )
        advice = (
            "Please consult a healthcare professional as soon as possible for proper medical evaluation."
        )
    elif risk_label == "Medium Risk":
        explanation = (
            f"The model predicts a moderate risk of heart disease. {reason_text} "
            f"The estimated probability is {prob_pct}%."
        )
        advice = (
            "It is a good idea to monitor your health, maintain healthy habits, and schedule regular checkups."
        )
    else:
        explanation = (
            f"The model predicts a lower risk of heart disease. {reason_text} "
            f"The estimated probability is {prob_pct}%."
        )
        advice = (
            "Continue healthy habits and routine medical checkups to maintain good heart health."
        )

    return explanation, advice


def predict_heart_risk(user_data: dict):
    input_df = prepare_input(user_data)

    predicted_class = int(model.predict(input_df)[0])

    if hasattr(model, "predict_proba"):
        class_index = list(model.classes_).index(DISEASE_CLASS)
        probability = float(model.predict_proba(input_df)[0][class_index])
    else:
        probability = 0.0

    risk_label = get_risk_label(probability)

    if risk_label == "High Risk":
        risk_message = "The model predicts a high risk of heart disease."
    elif risk_label == "Medium Risk":
        risk_message = "The model predicts a moderate risk of heart disease."
    else:
        risk_message = "The model predicts a lower risk of heart disease."

    explanation, advice = generate_explanation(user_data, risk_label, probability)

    return {
        "prediction": predicted_class,
        "risk_label": risk_label,
        "risk_message": risk_message,
        "probability": probability,
        "explanation": explanation,
        "advice": advice,
    }