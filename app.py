import streamlit as st
import joblib
import pandas as pd
import traceback
import joblib

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Mental Health Prediction",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------
st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:3rem;
    padding-right:3rem;
}

h1{
    text-align:center;
}

div[data-testid="stMetric"]{
    background-color:#1E1E1E;
    border-radius:15px;
    padding:20px;
    border:1px solid #444;
}

.stButton>button{
    width:100%;
    height:55px;
    font-size:20px;
    border-radius:12px;
    background:#0E9F6E;
    color:white;
    border:none;
    font-weight:bold;
}

.stButton>button:hover{
    background:#13B981;
}

.pred-box{
    padding:20px;
    border-radius:15px;
    background:#1f2937;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# LOAD MODEL
# -------------------------------------------------


try:
    model = joblib.load("Mental_Health_Model.pkl")
except Exception:
    traceback.print_exc()
    raise

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
st.sidebar.title("🧠 Mental Health Prediction")

st.sidebar.markdown("""
### About

This application predicts a student's **Mental Health Score**
using Machine Learning.

### Model

✅ Random Forest Regressor

### Built With

- Python
- Scikit-Learn
- Pandas
- Streamlit

---
Created by **Zeeshan Ahmad**
""")

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("🧠 Mental Health Prediction App")

st.markdown(
"""
Predict a student's mental health score based on
study habits, social media usage, lifestyle,
and academic information.
"""
)

st.divider()

# -------------------------------------------------
# INPUT SECTION
# -------------------------------------------------

left,right = st.columns(2)

with left:

    study_hours = st.slider(
        "📚 Study Hours / Day",
        0.0,
        15.0,
        4.0,
        0.25
    )

    age = st.slider(
        "🎂 Age",
        15,
        35,
        20
    )

    avg_daily_usage_hours = st.slider(
        "📱 Social Media Usage (Hours)",
        0.0,
        15.0,
        4.0,
        0.25
    )

    daily_unlocks = st.slider(
        "🔓 Daily Phone Unlocks",
        0,
        300,
        100
    )

    physical_activity_hours = st.slider(
        "🏃 Physical Activity (Hours)",
        0.0,
        6.0,
        1.0,
        0.25
    )

    sleep_hours = st.slider(
        "😴 Sleep Hours",
        3.0,
        12.0,
        7.0,
        0.25
    )

with right:

    stress_level = st.selectbox(
        "😟 Stress Level",
        ["Low", "Medium", "High", "Very High"]
    )

    gender = st.selectbox(
        "👤 Gender",
        ["Male", "Female"]
    )

    academic_level = st.selectbox(
        "🎓 Academic Level",
        ["High School", "Undergraduate", "Graduate"]
    )

    most_used_platform = st.selectbox(
        "📱 Most Used Platform",
        [
            "Instagram",
            "YouTube",
            "WhatsApp",
            "Facebook",
            "Twitter",
            "LinkedIn",
            "TikTok",
            "Snapchat",
            "WeChat",
            "LINE",
            "KakaoTalk",
            "VKontakte"
        ]
    )

    purpose_of_use = st.selectbox(
        "🎯 Primary Purpose of Use",
        [
            "Education",
            "Entertainment",
            "Networking",
            "News"
        ]
    )

    grouped_country = st.selectbox(
        "🌍 Country",
        [
            "India",
            "USA",
            "Canada",
            "UK",
            "Australia",
            "Germany",
            "France",
            "Mexico",
            "Turkey",
            "Other"
        ]
    )


predict = st.button(
    "🔍 Predict Mental Health Score",
    use_container_width=True
)

# -------------------------------------------------
# PREDICTION
# -------------------------------------------------

if predict:

    input_df = pd.DataFrame({
        "Study_Hours": [study_hours],
        "Age": [age],
        "Avg_Daily_Usage_Hours": [avg_daily_usage_hours],
        "Daily_Unlocks": [daily_unlocks],
        "Physical_Activity_Hours": [physical_activity_hours],
        "Sleep_Hours_Per_Night": [sleep_hours],
        "Stress_Level": [stress_level],
        "Gender": [gender],
        "Academic_Level": [academic_level],
        "Most_Used_Platform": [most_used_platform],
        "Purpose_Of_Use": [purpose_of_use],
        "Grouped_country": [grouped_country]
    })

    prediction = model.predict(input_df)[0]

    st.divider()

    st.header("📊 Prediction Result")

    col1, col2 = st.columns([2, 1])

    with col1:

        st.metric(
            label="Mental Health Score",
            value=f"{prediction:.2f} / 10"
        )

        progress = max(0.0, min(float(prediction) / 10, 1.0))
        st.progress(progress)

    with col2:

        if prediction >= 8:
            st.success("😊 Excellent Mental Health")

        elif prediction >= 6:
            st.info("🙂 Good Mental Health")

        elif prediction >= 4:
            st.warning("😐 Moderate Mental Health")

        else:
            st.error("⚠️ Needs Attention")

    st.markdown("---")

    st.subheader("💡 Personalized Recommendations")

    recommendations = []

    if sleep_hours < 7:
        recommendations.append(
            "😴 Try to get **7–9 hours of sleep** every night."
        )

    if physical_activity_hours < 1:
        recommendations.append(
            "🏃 Increase physical activity to at least **1 hour daily**."
        )

    if avg_daily_usage_hours > 6:
        recommendations.append(
            "📱 Reduce social media usage to improve focus and well-being."
        )

    if study_hours > 10:
        recommendations.append(
            "📚 Take regular study breaks to avoid burnout."
        )

    if stress_level in ["High", "Very High"]:
        recommendations.append(
            "🧘 Practice stress management techniques like meditation or deep breathing."
        )

    if len(recommendations) == 0:
        recommendations.append(
            "🎉 Great job! Your current lifestyle looks well balanced. Keep maintaining these healthy habits."
        )

    for tip in recommendations:
        st.write("•", tip)

    st.divider()

    st.subheader("📄 Input Summary")

    st.dataframe(
        input_df,
        use_container_width=True,
        hide_index=True
    )

# -------------------------------------------------
# FOOTER
# -------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style='text-align:center;color:gray;font-size:15px;'>

    🧠 <b>Mental Health Prediction App</b><br><br>

    Developed using
    <b>Python • Scikit-Learn • Streamlit</b><br><br>

    © 2026 Zeeshan Ahmad

    </div>
    """,
    unsafe_allow_html=True
)
st.markdown("---")

st.warning("""
⚠ **Disclaimer**

This application is developed for educational purposes only.
It is not a medical diagnosis and should not replace professional mental health advice.
""")