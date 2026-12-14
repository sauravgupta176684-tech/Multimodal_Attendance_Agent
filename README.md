\# Multimodal Attendance \& Engagement Agent (EduSense AI)



An AI-powered classroom intelligence system that combines vision metrics, audio context analysis, LLM-driven insights, and teaching recommendations into an interactive analytics dashboard.



\## Project Architecture

\- `backend/core/audio\_analysis.py` — Classroom ambient noise \& speech activity analysis

\- `backend/core/engagement\_scorer.py` — Multimodal engagement score computation

\- `backend/core/llm\_insights.py` — Classroom session insight generator

\- `backend/core/ai\_suggestions.py` — Actionable teaching recommendations

\- `backend/core/teacher\_profiles.py` — Instructor effectiveness \& class history metrics

\- `backend/core/recommendations\_engine.py` — Real-time alert \& attention recommendation rules

\- `backend/core/analytics\_service.py` — Session attention timelines \& student summaries

\- `backend/main.py` — End-to-end multimodal pipeline runner

\- `dashboard.py` — Interactive Streamlit classroom analytics dashboard



\## Output Screenshots



\### Dashboard Overview \& Attention Trend

!\[Dashboard Overview](screenshots/dashboard\_1.png)



\### AI Insights \& Teaching Recommendations

!\[AI Insights](screenshots/dashboard\_2.png)



\## How to Run Locally

```bash

pip install streamlit pandas

python backend/main.py

python -m streamlit run dashboard.py

