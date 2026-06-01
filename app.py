import streamlit as st
from utils.predict import predict_heart_risk

st.set_page_config(
    page_title="Heart Disease Risk Prediction Chatbot",
    page_icon="Heart Disease Risk Prediction Chatbot",
    layout="centered"
)

st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(99, 102, 241, 0.16), transparent 26%),
                radial-gradient(circle at top right, rgba(34, 211, 238, 0.10), transparent 22%),
                linear-gradient(180deg, #0b1220 0%, #0f172a 45%, #111827 100%);
            color: #e5e7eb;
        }

        html, body, [class*="css"] {
            color: #e5e7eb;
            font-family: "Segoe UI", sans-serif;
        }

        .block-container {
            max-width: 920px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .hero {
            text-align: center;
            margin-bottom: 1.5rem;
        }

        .hero-title {
            font-size: clamp(2rem, 4vw, 3rem);
            font-weight: 800;
            letter-spacing: -0.03em;
            margin-bottom: 0.5rem;
            color: #f8fafc;
        }

        .hero-subtitle {
            color: #cbd5e1;
            font-size: 1rem;
            line-height: 1.65;
            max-width: 760px;
            margin: 0 auto;
        }

        .top-card {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 18px;
            padding: 1rem 1.1rem;
            box-shadow: 0 14px 40px rgba(0, 0, 0, 0.24);
            margin-bottom: 1rem;
        }

        .section-card {
            background: rgba(15, 23, 42, 0.92);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 20px;
            padding: 1.25rem 1.25rem 1rem 1.25rem;
            box-shadow: 0 18px 50px rgba(0, 0, 0, 0.30);
        }

        div[data-testid="stForm"] {
            background: rgba(17, 24, 39, 0.96);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 18px;
            padding: 1.25rem 1.25rem 1rem 1.25rem;
            box-shadow: 0 18px 48px rgba(0, 0, 0, 0.26);
        }

        label, .stSelectbox label, .stNumberInput label {
            color: #e2e8f0 !important;
            font-weight: 600 !important;
        }

        .stCaption, .stMarkdown, .stText, p, span {
            color: #cbd5e1;
        }

        div[data-baseweb="select"] > div,
        input {
            background-color: #0b1220 !important;
            color: #e5e7eb !important;
            border: 1px solid rgba(255, 255, 255, 0.10) !important;
            border-radius: 14px !important;
        }

        .stButton > button {
            width: 100%;
            background: linear-gradient(90deg, #6366f1 0%, #22d3ee 100%);
            color: white;
            border: none;
            border-radius: 14px;
            padding: 0.80rem 1rem;
            font-weight: 700;
            box-shadow: 0 12px 28px rgba(34, 211, 238, 0.18);
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 16px 34px rgba(34, 211, 238, 0.24);
        }

        .note-box {
            background: rgba(15, 23, 42, 0.75);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 0.95rem 1rem;
            color: #cbd5e1;
            line-height: 1.65;
            margin-bottom: 1rem;
        }

        .result-card {
            background: linear-gradient(180deg, rgba(30, 41, 59, 0.94), rgba(15, 23, 42, 0.98));
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 18px;
            padding: 1.15rem 1.15rem 1rem 1.15rem;
            box-shadow: 0 18px 50px rgba(0, 0, 0, 0.30);
        }

        .result-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #f8fafc;
            margin-bottom: 0.75rem;
        }

        .risk-pill {
            display: inline-block;
            padding: 0.40rem 0.80rem;
            border-radius: 999px;
            font-weight: 700;
            border: 1px solid rgba(255,255,255,0.08);
            margin-bottom: 0.9rem;
        }

        .low {
            background: rgba(34, 197, 94, 0.14);
            color: #86efac;
        }

        .medium {
            background: rgba(245, 158, 11, 0.14);
            color: #fcd34d;
        }

        .high {
            background: rgba(239, 68, 68, 0.14);
            color: #fca5a5;
        }

        .sub-heading {
            font-size: 1rem;
            font-weight: 700;
            color: #f8fafc;
            margin-top: 0.8rem;
            margin-bottom: 0.35rem;
        }

        .text-light {
            color: #cbd5e1;
            line-height: 1.65;
            font-size: 0.97rem;
        }

        .stAlert {
            border-radius: 14px;
        }

        hr {
            border-color: rgba(255,255,255,0.08) !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="hero">
        <div class="hero-title">Heart Disease Risk Prediction Chatbot</div>
        <div class="hero-subtitle">
            Answer the questions below in simple language. The system will convert your answers into a
            risk prediction with explanation and advice.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="top-card">
        Use the form below to enter patient details. If you do not know the advanced heart test details,
        the app will use default values automatically.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<div class='section-card'>", unsafe_allow_html=True)

with st.form("heart_form"):
    age = st.number_input("What is your age?", min_value=1, max_value=120, value=52)

    gender_choice = st.selectbox(
        "What is your gender?",
        options=["Female", "Male"]
    )
    sex = 0 if gender_choice == "Female" else 1

    chest_pain_choice = st.selectbox(
        "How would you describe your chest discomfort?",
        options=[
            "I do not have chest pain",
            "Mild discomfort",
            "Pain during activity",
            "Severe pain even at rest"
        ]
    )
    cp_map = {
        "I do not have chest pain": 0,
        "Mild discomfort": 1,
        "Pain during activity": 2,
        "Severe pain even at rest": 3
    }
    cp = cp_map[chest_pain_choice]

    trestbps = st.number_input(
        "What is your resting blood pressure?",
        min_value=50,
        max_value=250,
        value=130
    )

    chol = st.number_input(
        "What is your cholesterol level?",
        min_value=50,
        max_value=700,
        value=240
    )

    fbs_choice = st.selectbox(
        "Have you ever been told your blood sugar is high?",
        options=["No", "Yes"]
    )
    fbs = 0 if fbs_choice == "No" else 1

    thalach = st.number_input(
        "What was your highest heart rate during activity or testing?",
        min_value=50,
        max_value=250,
        value=150
    )

    exang_choice = st.selectbox(
        "Do you feel chest pain or discomfort during physical activity?",
        options=["No", "Yes"]
    )
    exang = 0 if exang_choice == "No" else 1

    st.markdown("### Heart Test Information")

    knows_test_info = st.selectbox(
        "Do you know any previous heart test details?",
        options=["No, I do not know them", "Yes, I know them"]
    )

    if knows_test_info == "No, I do not know them":
        st.caption("Default values will be used for the advanced test-based fields.")
        restecg = 0
        oldpeak = 0.0
        slope = 1
        ca = 0
        thal = 2
    else:
        restecg_choice = st.selectbox(
            "What did your ECG or heart tracing show?",
            options=[
                "Normal",
                "Mild irregularity",
                "Abnormal"
            ]
        )
        restecg_map = {
            "Normal": 0,
            "Mild irregularity": 1,
            "Abnormal": 2
        }
        restecg = restecg_map[restecg_choice]

        oldpeak_level = st.selectbox(
            "How much stress-related change was mentioned in your heart test?",
            options=[
                "None",
                "Low",
                "Moderate",
                "High"
            ]
        )
        oldpeak_map = {
            "None": 0.0,
            "Low": 1.0,
            "Moderate": 2.5,
            "High": 4.0
        }
        oldpeak = oldpeak_map[oldpeak_level]

        slope_choice = st.selectbox(
            "How was your exercise heart test described?",
            options=[
                "Normal / improving",
                "Flat",
                "Concerning"
            ]
        )
        slope_map = {
            "Normal / improving": 0,
            "Flat": 1,
            "Concerning": 2
        }
        slope = slope_map[slope_choice]

        ca_choice = st.selectbox(
            "How many blocked vessels were mentioned by a doctor?",
            options=[
                "None",
                "One",
                "Two",
                "Three or more"
            ]
        )
        ca_map = {
            "None": 0,
            "One": 1,
            "Two": 2,
            "Three or more": 3
        }
        ca = ca_map[ca_choice]

        thal_choice = st.selectbox(
            "Did a doctor mention any blood flow or heart muscle issue?",
            options=[
                "No",
                "Mild",
                "Moderate",
                "Severe"
            ]
        )
        thal_map = {
            "No": 0,
            "Mild": 1,
            "Moderate": 2,
            "Severe": 3
        }
        thal = thal_map[thal_choice]

    submitted = st.form_submit_button("Predict Risk")

st.markdown("</div>", unsafe_allow_html=True)

if submitted:
    user_data = {
        "age": int(age),
        "sex": int(sex),
        "cp": int(cp),
        "trestbps": int(trestbps),
        "chol": int(chol),
        "fbs": int(fbs),
        "restecg": int(restecg),
        "thalach": int(thalach),
        "exang": int(exang),
        "oldpeak": float(oldpeak),
        "slope": int(slope),
        "ca": int(ca),
        "thal": int(thal),
    }

    result = predict_heart_risk(user_data)
    risk_pct = round(result["probability"] * 100, 2)

    if result["risk_label"] == "High Risk":
        pill_class = "high"
    elif result["risk_label"] == "Medium Risk":
        pill_class = "medium"
    else:
        pill_class = "low"

    st.write("")
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-title">Prediction Result</div>
            <div class="risk-pill {pill_class}">{result['risk_label']}</div>
        """,
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)
    with c1:
        st.metric("Estimated Risk Probability", f"{risk_pct}%")
    with c2:
        st.metric("Model Output", str(result["prediction"]))

    st.markdown("<div class='sub-heading'>Explanation</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='text-light'>{result['explanation']}</div>", unsafe_allow_html=True)

    st.markdown("<div class='sub-heading'>Safety Advice</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='text-light'>{result['advice']}</div>", unsafe_allow_html=True)

    st.warning(
        "This system provides a machine learning-based risk assessment and is not a substitute for professional medical diagnosis."
    )

    st.markdown("</div>", unsafe_allow_html=True)