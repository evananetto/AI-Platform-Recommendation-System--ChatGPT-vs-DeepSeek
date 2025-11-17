import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

# LOAD MODEL, SCALER, AND COLUMNS

model = joblib.load("best_model.pkl")
scaler = joblib.load("scaler.pkl")

with open("model_columns.json", "r") as f:
    model_columns = json.load(f)

# Averages from your dataset
AVG_ACCURACY = 0.8507
AVG_EXPERIENCE = 1.6267
AVG_INPUT = 100  # safe middle point


# -------------------------------------------
# 🔧 FIXED TOPIC MAPPING (IMPORTANT)
# -------------------------------------------
topic_column_map = {
    "Best Practices": "Topic_Category_Best Practices",
    "Code Optimization": "Topic_Category_Code Optimization",
    "Content Creation": "Topic_Category_Content Creation",
    "Debugging": "Topic_Category_Debugging",
    "Education": "Topic_Category_Education",
    "Implementation Help": "Topic_Category_Implementation Help",
    "Professional Writing": "Topic_Category_Professional Writing"
}

# -------------------------------------------
# PREDICTION FUNCTION
# -------------------------------------------

def predict_platform(query_length, speed_pref, topic, language, is_technical, is_new_user):

    text_len = 200 if query_length == "Long" else 50
    speed = 0.5 if speed_pref == "Fast" else 3.0
    technical = 1 if is_technical == "Yes" else 0
    new_user = 1 if is_new_user == "Yes" else 0

    # Create empty template
    template = pd.DataFrame(columns=model_columns)
    template.loc[0] = 0

    # Numerical values
    template.loc[0, "Response_Speed_sec"] = speed
    template.loc[0, "Response_Accuracy"] = AVG_ACCURACY
    template.loc[0, "User_Experience_Score"] = AVG_EXPERIENCE
    template.loc[0, "Input_Text_Length"] = text_len

    # Binary fields
    template.loc[0, "New_Users"] = new_user
    template.loc[0, "Query_Type_Technical"] = technical

    # -------------------------------------------
    # 🔧 FIXED: Proper topic column activation
    # -------------------------------------------
    topic_col = topic_column_map[topic]
    if topic_col in template.columns:
        template.loc[0, topic_col] = 1

    # Language one-hot
    lang_col = f"Language_{language}"
    if lang_col in template.columns:
        template.loc[0, lang_col] = 1

    # Scale numerical values
    scale_cols = [
        "Response_Speed_sec",
        "Response_Accuracy",
        "User_Experience_Score",
        "Input_Text_Length"
    ]
    template[scale_cols] = scaler.transform(template[scale_cols])

    pred = model.predict(template)[0]
    return "ChatGPT" if pred == 0 else "DeepSeek"



# -------------------------------------------
# STREAMLIT UI
# -------------------------------------------

st.set_page_config(page_title="AI Platform Recommendation", layout="centered")

# TITLE
st.markdown(
    """
    <h1 style='text-align:center; color:white;'>🤖 AI Platform Recommendation System</h1>
    <p style='text-align:center; color:#bbbbbb; margin-top:-10px;'>
        Get instant recommendations based on your query style.
    </p>
    """,
    unsafe_allow_html=True
)

# MAIN CONTAINER
with st.container():
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        "<h3 style='color:white;'>📝 Provide Your Query Details</h3>",
        unsafe_allow_html=True
    )

    # QUERY LENGTH
    query_length = st.radio("Query Length", ["Short", "Long"], horizontal=True)

    # SPEED
    speed_pref = st.radio("Preferred Response Style", ["Fast", "Detailed"], horizontal=True)

    # TOPIC
    topics = list(topic_column_map.keys())
    topic = st.selectbox("Topic Category", topics)

    # LANGUAGE
    language_full = st.selectbox("Language", ["English", "Spanish", "French", "Chinese"])
    language_map = {"English": "en", "Spanish": "es", "French": "fr", "Chinese": "zh"}
    language = language_map[language_full]

    # TECHNICAL
    is_technical = st.radio("Is it a Technical Query?", ["Yes", "No"], horizontal=True)

    # NEW USER
    is_new_user = st.radio("Are You a New User?", ["No", "Yes"], horizontal=True)


# -------------------------------------------
# BUTTON STYLE
# -------------------------------------------

button_style = """
<style>
    .recommend-btn {
        background-color: transparent;
        color: white;
        border: 1.5px solid #5c6bc0;
        padding: 10px 22px;
        border-radius: 12px;
        font-size: 16px;
        cursor: pointer;
        transition: 0.2s ease;
        white-space: nowrap;
    }
    .recommend-btn:hover {
        background-color: #5c6bc0;
        color: white;
    }
</style>

<script>
const btn = window.parent.document.querySelector('button[k-recommend]');
if (btn) { btn.classList.add('recommend-btn'); }
</script>
"""

st.markdown(button_style, unsafe_allow_html=True)

submit = st.button("Get Recommendation", key="recommend")


# -------------------------------------------
# RESULT CARD
# -------------------------------------------

if submit:
    platform = predict_platform(
        query_length=query_length,
        speed_pref=speed_pref,
        topic=topic,
        language=language,
        is_technical=is_technical,
        is_new_user=is_new_user
    )

    emoji = "🌀" if platform == "ChatGPT" else "🐋"

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div style="
            background-color: rgba(255,255,255,0.08);
            padding: 10px 16px;
            border-radius: 10px;
            width: 260px;
            margin: auto;
            text-align: center;
            color: white;
            font-family: 'Segoe UI', sans-serif;
        ">
            <div style="font-size: 18px; font-weight: 600; margin-bottom: 4px;">
                🔮 Recommended Platform
            </div>
            <div style="font-size: 26px; font-weight: 700; margin-top: 0;">
                {emoji} {platform}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
