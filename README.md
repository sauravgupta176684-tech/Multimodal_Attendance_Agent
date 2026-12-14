
# Multimodal Attendance & Engagement Agent (EduSense AI)

An AI-powered classroom intelligence system that combines vision metrics, audio context analysis, LLM-driven insights, and teaching recommendations into an interactive analytics dashboard.

## Project Architecture
- `backend/core/audio_analysis.py` — Classroom ambient noise & speech activity analysis
- `backend/core/engagement_scorer.py` — Multimodal engagement score computation
- `backend/core/llm_insights.py` — Classroom session insight generator
- `backend/core/ai_suggestions.py` — Actionable teaching recommendations
- `backend/core/teacher_profiles.py` — Instructor effectiveness & class history metrics
- `backend/core/recommendations_engine.py` — Real-time alert & attention recommendation rules
- `backend/core/analytics_service.py` — Session attention timelines & student summaries
- `backend/main.py` — End-to-end multimodal pipeline runner
- `dashboard.py` — Interactive Streamlit classroom analytics dashboard

## Output Screenshots

### 1. Live Classroom Monitor & Face Detection
![Live Classroom Monitor](screenshots/dashboard_1.png)

### 2. Teacher Profile & Effectiveness Insights
![Teacher Profile](screenshots/dashboard_2.png)

### 3. Session Analytics & Trends
![Session Analytics](screenshots/dashboard_3.png)

## How to Run Locally
```bash
pip install streamlit pandas
python backend/main.py
python -m streamlit run dashboard.py
## How to Run Locally
```bash
pip install streamlit pandas
python backend/main.py
python -m streamlit run dashboard.py