#  BASIC STRUCTURE OF THE CODE
# # using steam lit for frontend
# import streamlit as st
# import pandas as pd
# import joblib

# model = joblib.load("KNN.heart.pkl")
# sc = joblib.load("sc.pkl")
# expected_columns = joblib.load("columns.pkl")

# # now collecting the data
# st.title("CardioPredict AI")
# st.caption("Developed by Rajat")
# st.markdown("Provide the following details")

# age = st.slider("Age",18,100,40)
# sex = st.selectbox("SEX", ['M','F'])
# chest_pain = st.selectbox("Chest Pain Type",["ATA","NAP","TA","ASY"])
# resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80,200,120)
# Cholestrol = st.number_input("Cholesterol (mg/dL)", 100,600,200)
# fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0,1])
# resting_ecg = st.selectbox("Resting ECG", ["Normal", "St" , "LVW"])
# max_hr = st.slider("Max Heart Rate", 60, 220 , 150)
# exercise_angina = st.selectbox("Exercise Inducted Angina", ["Y","N"])
# oldpeak = st.slider("Oldpeak (St Depression)", 0.0,6.0, 1.0)
# st_slope = st.selectbox("ST Slope",["Up","Flat","Down"])


# if st.button("Predict"):
#     raw_input = {
#         'Age' : age,
#         'RestingBp' : resting_bp,
#         'Cholestrol' : Cholestrol,
#         'FastingBS' : fasting_bs,
#         'MaxHR' : max_hr,
#         'Oldpeak' : oldpeak,
#         'Sex' + sex : 1,
#         'ChestPainType' + chest_pain : 1,
#         'RestingECG_' + resting_ecg :1,
#         'ExerciseAngina' + exercise_angina :1,
#         'ST_Slope' + st_slope :1
#     }

#     input_df = pd.DataFrame([raw_input])

#     for col in expected_columns:
#         if col not in input_df.columns:
#             input_df[col] = 0

#     input_df = input_df[expected_columns]
#     scaled_input = sc.transform(input_df)
#     prediction = model.predict(scaled_input)[0]

#     if prediction == 1:
#         st.error("High Risk of Hear Disease")

#     else:
#         st.success("Low Risk of Heart Disease")




# DESIGEND UI
import streamlit as st
import pandas as pd
import joblib

# ==========================

# PAGE CONFIG

# ==========================

st.set_page_config(
page_title="CardioPredict AI",
page_icon="❤️",
layout="wide",
initial_sidebar_state="expanded"
)

# ==========================

# LOAD MODEL

# ==========================

model = joblib.load("KNN.heart.pkl")
sc = joblib.load("sc.pkl")
expected_columns = joblib.load("columns.pkl")

# ==========================

# CUSTOM CSS

# ==========================

st.markdown("""

<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"]{
    font-family: 'Poppins', sans-serif;
}
/* Form Labels */
.stSelectbox label,
.stSlider label,
.stNumberInput label {
    color: #ffffff !important;
    font-size: 20px !important;
    font-weight: 700 !important;
}

/* Background */
.stApp{
    background: linear-gradient(
        135deg,
        #081120,
        #0f1f3d,
        #102a43
    );
    color:white;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    border-radius: 15px;
    padding: 15px;
    border: 1px solid rgba(255,255,255,0.1);
}

[data-testid="stMetricLabel"] {
    color: #4fd1ff !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 32px !important;
    font-weight: 700 !important;
}

/* Hero Section */
.hero{
    text-align:center;
    padding:40px;
    border-radius:20px;
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(20px);
    border:1px solid rgba(255,255,255,0.1);
    margin-bottom:30px;
}

.hero h1{
    color:#4fd1ff;
    font-size:3rem;
}

.hero p{
    color:#d6eaff;
}

/* Glass Cards */
.glass{
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(18px);
    border-radius:20px;
    padding:25px;
    border:1px solid rgba(255,255,255,0.1);
    margin-bottom:20px;
}

/* Result Cards */
.success-card{
    background:rgba(0,255,150,0.15);
    border-left:5px solid #00ff99;
    padding:20px;
    border-radius:15px;
}

.danger-card{
    background:rgba(255,0,0,0.15);
    border-left:5px solid red;
    padding:20px;
    border-radius:15px;
}

/* Footer */
.footer{
    text-align:center;
    margin-top:50px;
    padding:20px;
    color:#b8c7d9;
}

/* Button */
.stButton > button{
    width:100%;
    height:60px;
    font-size:18px;
    font-weight:bold;
    border:none;
    border-radius:15px;
    color:white;
    background:linear-gradient(90deg,#00c6ff,#0072ff);
}

.stButton > button:hover{
    transform:scale(1.02);
}

</style>

""", unsafe_allow_html=True)

# ==========================

# SIDEBAR

# ==========================

with st.sidebar:


        st.title("🩺 CardioPredict AI")

        st.markdown("---")

        st.subheader("Project Overview")
        st.write(
            "AI-powered cardiovascular risk prediction system "
            "built using Machine Learning."
        )

        st.markdown("---")

        st.subheader("Technology Stack")

        st.markdown("""
        - Python
        - Machine Learning
        - K-Nearest Neighbors (KNN)
        - Streamlit
        - Scikit-Learn
        - Pandas
        - Joblib
        """)

        st.markdown("---")

        st.subheader("Trained & Developed")
        st.write("Rajat Kumar")


# ==========================

# HERO SECTION

# ==========================

st.markdown("""

<div class="hero">
    <h1>❤️ CardioPredict AI</h1>
    <h3>Intelligent Heart Disease Prediction System</h3>
    <p>
    AI-powered cardiovascular risk assessment platform
    designed for early heart disease detection.
    </p>
    <p><b>Developed by Rajat Kumar</b></p>
</div>
""", unsafe_allow_html=True)

# ==========================

# KPI METRICS

# ==========================

col1, col2, col3, col4 = st.columns(4)

cards = [
    ("Patients", "5K+"),
    ("Accuracy", "89%"),
    ("Model", "KNN"),
    ("Status", "Online")
]

for col, (title, value) in zip([col1, col2, col3, col4], cards):
    with col:
        st.markdown(f"""
        <div style="
            background: rgba(255,255,255,0.08);
            backdrop-filter: blur(15px);
            border-radius: 15px;
            padding: 20px;
            text-align:center;
            border:1px solid rgba(255,255,255,0.1);
        ">
            <h4 style="color:#4fd1ff;margin-bottom:10px;">
                {title}
            </h4>
            <h2 style="color:white;">
                {value}
            </h2>
        </div>
        """, unsafe_allow_html=True)

# ==========================

# FORM CARD

# ==========================

st.markdown('<div class="glass">', unsafe_allow_html=True)

st.subheader("Patient Assessment Form")

# Personal Information

st.markdown(
    "<h2 style='color:#4fd1ff;'>Personal Information</h2>",
    unsafe_allow_html=True
)

c1,c2 = st.columns(2)

with c1:
    age = st.slider("Age",18,100,40)

with c2:
    sex = st.selectbox("Gender",["M","F"])

# Clinical Indicators

st.markdown(
    "<h2 style='color:#4fd1ff;'>Clinical Indicators</h2>",
    unsafe_allow_html=True
)

c3,c4,c5 = st.columns(3)

with c3:
    resting_bp = st.number_input(
    "Resting Blood Pressure",
    80,200,120
    )

with c4:
    Cholestrol = st.number_input(
    "Cholesterol",
    100,600,200
    )

with c5:
    fasting_bs = st.selectbox(
    "Fasting Blood Sugar",
    [0,1]
    )

# Cardiac Measurements

st.markdown(
    "<h2 style='color:#4fd1ff;'>Cardiac Measurements</h2>",
    unsafe_allow_html=True
)

a,b,c = st.columns(3)

with a:
    chest_pain = st.selectbox(
    "Chest Pain Type",
    ["ATA","NAP","TA","ASY"]
    )


    resting_ecg = st.selectbox(
        "Resting ECG",
        ["Normal","St","LVW"]
    )


with b:
    max_hr = st.slider(
    "Max Heart Rate",
    60,220,150
    )

exercise_angina = st.selectbox(
    "Exercise Angina",
    ["Y","N"]
)


with c:
    oldpeak = st.slider(
    "Oldpeak",
    0.0,6.0,1.0
    )


st_slope = st.selectbox(
    "ST Slope",
    ["Up","Flat","Down"]
)


predict = st.button("🔍 Analyze Patient Risk")

st.markdown('</div>', unsafe_allow_html=True)

# ==========================

# PREDICTION LOGIC

# KEEPING YOUR LOGIC

# ==========================

if predict:


    raw_input = {
        'Age': age,
        'RestingBp': resting_bp,
        'Cholestrol': Cholestrol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex' + sex: 1,
        'ChestPainType' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina' + exercise_angina: 1,
        'ST_Slope' + st_slope: 1
    }

    input_df = pd.DataFrame([raw_input])

    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]

    scaled_input = sc.transform(input_df)

    prediction = model.predict(scaled_input)[0]

    st.markdown("## Prediction Result")

    if prediction == 1:

        st.markdown("""
        <div class="danger-card">
        <h2>⚠ High Risk Detected</h2>
        <p>
        The model indicates a higher probability of heart disease.
        Professional medical consultation is recommended.
        </p>
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="success-card">
        <h2>✅ Low Risk Detected</h2>
        <p>
        The model indicates a lower probability of heart disease.
        Continue maintaining a healthy lifestyle.
        </p>
        </div>
        """, unsafe_allow_html=True)


# ==========================

# FOOTER

# ==========================

st.markdown("""

<div class="footer">
<hr>
<h4>CardioPredict AI</h4>
Machine Learning Heart Disease Prediction System<br>
Developed by Rajat Kumar<br>
2026
</div>
""", unsafe_allow_html=True)
