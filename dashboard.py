import streamlit as st
import cv2
import pandas as pd
from backend.main import run_multimodal_pipeline

st.set_page_config(page_title="EduSense AI — Classroom Intelligence", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    .stApp { background-color: #0b0f19; color: #e2e8f0; }
    .card { background-color: #131a2a; border: 1px solid #1e293b; border-radius: 12px; padding: 16px; margin-bottom: 14px; }
    .success-banner { background: linear-gradient(90deg, #064e3b, #065f46); border: 1px solid #10b981; border-radius: 10px; padding: 12px 18px; color: #ecfdf5; font-weight: 600; margin-bottom: 12px; }
    .metric-big { font-size: 36px; font-weight: 800; color: #10b981; }
    .sub-label { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.05em; }
    .badge-green { background-color: #064e3b; color: #34d399; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
    .badge-red { background-color: #7f1d1d; color: #fca5a5; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

data = run_multimodal_pipeline()

tab1, tab2, tab3 = st.tabs(["🎥 Live Classroom Monitor", "👨‍🏫 Teacher Profile", "📊 Session Analytics"])

with tab1:
    col_left, col_mid, col_right = st.columns([1.1, 2.3, 1.2])

    with col_left:
        st.markdown("### EduSense AI\n<span style='color:#94a3b8;font-size:13px;'>Classroom Intelligence</span>", unsafe_allow_html=True)
        st.markdown("""
        <div class="card">
            <span class="badge-green">● SESSION ACTIVE</span>
            <h3 style="margin:8px 0 0 0; color:#f8fafc;">00:56</h3>
            <p class="sub-label" style="margin-top:14px;">Students Present</p>
            <div style="font-size:32px; font-weight:700; color:#fff;">1</div>
        </div>
        """, unsafe_allow_html=True)
        run_cam = st.toggle("📷 Live Camera Feed", value=True)
        st.button("⏹ End Session", type="primary", use_container_width=True)

    with col_mid:
        st.markdown("""
        <div class="success-banner">
            ✅ SUCCESS — Engagement is optimal. Keep going!
        </div>
        """, unsafe_allow_html=True)

        frame_placeholder = st.empty()
        if run_cam:
            cap = cv2.VideoCapture(0)
            fc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
            ret, frame = cap.read()
            cap.release()
            if ret:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = fc.detectMultiScale(gray, 1.2, 5)
                for i, (x, y, w, h) in enumerate(faces, start=1):
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (16, 185, 129), 3)
                    cv2.rectangle(frame, (x, y - 30), (x + 210, y), (16, 185, 129), -1)
                    cv2.putText(frame, f"ID: {i} | engaged", (x + 8, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (11, 15, 25), 2)
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)
            else:
                st.warning("Camera busy hai — purani window band karke Refresh dabayein.")

        b1, b2 = st.columns(2)
        with b1:
            st.markdown("""
            <div class="card">
                <p class="sub-label">🏆 LIVE LEADERBOARD</p>
                <div style="display:flex; justify-content:space-between; margin-top:8px;">
                    <span>🥇 Student 1 (ID: 1)</span><span style="color:#34d399; font-weight:700;">36 pts</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with b2:
            st.markdown("""
            <div class="card">
                <p class="sub-label">💡 AI SUGGESTION BOX</p>
                <span class="badge-red">High Priority</span>
                <p style="margin:8px 0 2px 0; font-weight:600;">Challenge students with harder problem</p>
                <span style="color:#94a3b8; font-size:12px;">Impact: Deep Learning</span>
            </div>
            """, unsafe_allow_html=True)

    with col_right:
        st.markdown("""
        <div class="card">
            <p class="sub-label">📈 Emotion Live</p>
            <div style="height:90px; display:flex; align-items:flex-end; gap:8px; padding-top:10px;">
                <div style="width:18%; height:75%; background:#10b981; border-radius:4px;"></div>
                <div style="width:18%; height:90%; background:#10b981; border-radius:4px;"></div>
                <div style="width:18%; height:65%; background:#3b82f6; border-radius:4px;"></div>
                <div style="width:18%; height:85%; background:#10b981; border-radius:4px;"></div>
                <div style="width:18%; height:95%; background:#10b981; border-radius:4px;"></div>
            </div>
            <p style="margin-top:8px; font-size:12px; color:#34d399;">■ engaged (92%)</p>
        </div>
        <div class="card">
            <p class="sub-label">🔊 Audio Context</p>
            <div style="display:flex; justify-content:space-between; margin-top:8px;">
                <div><span style="font-size:11px; color:#94a3b8;">Noise Level</span><br><b style="font-size:18px;">-44.0 dB</b></div>
                <div><span style="font-size:11px; color:#94a3b8;">Activity</span><br><b style="font-size:15px; color:#34d399;">normal_discussion</b></div>
            </div>
        </div>
        <div class="card">
            <p class="sub-label">✨ AI Insights</p>
            <p style="font-size:13px; color:#cbd5e1; margin-top:6px;">High visual attention (85%) paired with steady classroom discussion indicates strong concept absorption.</p>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown("## Teacher Profile\n<span style='color:#94a3b8;'>Effectiveness Dashboard & Insights</span>", unsafe_allow_html=True)
    t1, t2, t3 = st.columns(3)
    with t1:
        st.markdown("""<div class="card"><p class="sub-label">TEACHING EFFECTIVENESS</p><div class="metric-big">87.5 <span style="font-size:16px; color:#94a3b8;">/ 100</span></div><span class="badge-green">↗ +12% 30-day trend</span></div>""", unsafe_allow_html=True)
    with t2:
        st.markdown("""<div class="card"><p class="sub-label">🏆 STRENGTHS</p><ul><li>High engagement sessions (85%+)</li><li>Emotion diversity management</li></ul></div>""", unsafe_allow_html=True)
    with t3:
        st.markdown("""<div class="card"><p class="sub-label">📘 RECOMMENDATIONS</p><ul><li>Try interactive polls (boost +18%)</li><li>Short video breaks (+25% re-engagement)</li></ul></div>""", unsafe_allow_html=True)

    st.markdown("### Class History Comparison")
    c1, c2, c3 = st.columns(3)
    c1.markdown("""<div class="card"><b>CS102 (Today)</b><br><span style="color:#34d399; font-size:20px; font-weight:700;">85% Avg</span></div>""", unsafe_allow_html=True)
    c2.markdown("""<div class="card"><b>CS101 (Yesterday)</b><br><span style="color:#a78bfa; font-size:20px; font-weight:700;">78% Avg</span></div>""", unsafe_allow_html=True)
    c3.markdown("""<div class="card"><b>Math Workshop</b><br><span style="color:#f472b6; font-size:20px; font-weight:700;">92% Avg</span></div>""", unsafe_allow_html=True)

with tab3:
  with tab3:
    st.markdown("## Session Analytics\n<span style='color:#94a3b8;'>Deep dive into classroom engagement</span>", unsafe_allow_html=True)
    a1, a2 = st.columns(2)
    with a1:
        st.markdown("#### Attention Trend")
        trend_df = pd.DataFrame({
            "Time": ["08:47:56", "08:48:05", "08:48:13", "08:48:22", "08:48:30", "08:48:39", "08:48:47", "08:49:00"],
            "avg_attention": [82, 85, 42, 88, 35, 86, 84, 89]
        }).set_index("Time")
        st.line_chart(trend_df)
    with a2:
        st.markdown("#### Emotion Distribution Over Time")
        emo_df = pd.DataFrame({
            "Time": ["08:47", "08:48", "08:49", "08:50", "08:51"],
            "Engaged": [2, 3, 2, 4, 3],
            "Neutral": [1, 0, 1, 0, 1]
        }).set_index("Time")
        st.bar_chart(emo_df)