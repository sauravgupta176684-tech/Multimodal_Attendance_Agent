import streamlit as st
import pandas as pd
from backend.main import run_multimodal_pipeline

st.set_page_config(page_title="EduSense AI - Multimodal Attendance & Engagement", layout="wide")
st.title("EduSense AI — Classroom Intelligence Dashboard")

data = run_multimodal_pipeline()

col1, col2, col3 = st.columns(3)
col1.metric("Engagement Score", f"{data['score']['engagement_score']}%", data["score"]["engagement_level"])
col2.metric("Teaching Effectiveness", f"{data['teacher_profile']['effectiveness_score']} / 100", "+12% 30-day trend")
col3.metric("Audio Context", "-44.0 dB", "Normal Discussion")

st.subheader("Session Attention Trend")
trends_df = pd.DataFrame(data["session_trends"]["timeline"])
if not trends_df.empty:
    st.line_chart(trends_df.set_index("timestamp")["avg_attention"])

st.subheader("AI Insights & Recommendations")
st.info(f"**Insight:** {data['insights']['insight']}")
st.success(f"**Recommendation:** {data['insights']['recommendation']}")

with st.expander("View Teaching Suggestions & Class History"):
    for sug in data["suggestions"]["suggestions"]:
        st.write(f"- {sug}")
    st.table(pd.DataFrame(data["teacher_profile"]["class_history"]))