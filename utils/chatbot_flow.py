from predict import predict_heart_risk

QUESTIONS = [
    {"feature": "age", "question": "What is your age?"},
    {"feature": "sex", "question": "Enter gender (1 = Male, 0 = Female):"},
    {"feature": "cp", "question": "Chest pain type (0-3):"},
    {"feature": "trestbps", "question": "Resting blood pressure:"},
    {"feature": "chol", "question": "Cholesterol level:"},
    {"feature": "fbs", "question": "Fasting blood sugar > 120? (1 = Yes, 0 = No):"},
    {"feature": "restecg", "question": "Resting ECG result (0-2):"},
    {"feature": "thalach", "question": "Maximum heart rate achieved:"},
    {"feature": "exang", "question": "Exercise induced angina? (1 = Yes, 0 = No):"},
    {"feature": "oldpeak", "question": "Oldpeak value:"},
    {"feature": "slope", "question": "Slope value (0-2):"},
    {"feature": "ca", "question": "Number of major vessels (0-4):"},
    {"feature": "thal", "question": "Thal value (0-3):"}
]

def collect_user_data():
    user_data = {}

    for item in QUESTIONS:
        feature = item["feature"]
        question = item["question"]

        answer = input(question + " ")

        if feature == "oldpeak":
            user_data[feature] = float(answer)
        else:
            user_data[feature] = int(answer)

    return user_data

def run_chatbot():
    print("Welcome to Heart Disease Risk Prediction Chatbot")
    print("-" * 50)

    user_data = collect_user_data()

    result = predict_heart_risk(user_data)

    print("\nPrediction Result")
    print("-" * 50)

    print("Risk Level:", result["risk_label"])
    print("Estimated Risk Probability:", round(result["probability"] * 100, 2), "%")
    print("Message:", result["risk_message"])

if __name__ == "__main__":
    run_chatbot()