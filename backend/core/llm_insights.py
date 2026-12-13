import os
try:
    from groq import Groq
except Exception:
    Groq = None

class InsightGenerator:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY", "")
        self.client = Groq(api_key=self.api_key) if (Groq and self.api_key) else None

    def generate_classroom_insight(self, session_data: dict) -> dict:
        prompt = (
            f"Analyze this classroom session data and return a brief insight and actionable recommendation:\n"
            f"Attendance Count: {session_data.get('attendance_count', 0)}, "
            f"Average Attention Score: {session_data.get('attention_score', 0.0)}, "
            f"Audio Engagement: {session_data.get('audio_engagement', 'Low')}, "
            f"Noise Level (dB): {session_data.get('noise_db', -50.0)}"
        )

        try:
            if not self.client:
                raise RuntimeError("Groq client not configured; using rule-based fallback.")

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert educational AI assistant. Provide brief, professional, and actionable insights for classroom engagement."
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model="mixtral-8x7b-32768",
                temperature=0.5,
                max_tokens=150,
            )

            response_text = chat_completion.choices[0].message.content

            # Simple Parsing
            insight = "Class status is stable."
            recommendation = "Maintain current pace."
            lines = [line.strip() for line in response_text.splitlines() if line.strip()]
            if lines:
                insight = lines[0]
            if len(lines) > 1:
                recommendation = lines[1]

            return {
                "insight": insight,
                "recommendation": recommendation,
                "raw_response": response_text
            }
        except Exception:
            # Rule-based fallback so it runs cleanly without an API key
            attention = session_data.get("attention_score", 0.5)
            audio = session_data.get("audio_engagement", "Low")
            if attention >= 0.7 and audio in ("High", "Moderate"):
                insight = "High student engagement with active classroom participation."
                recommendation = "Continue interactive questioning and maintain current pace."
            elif attention < 0.4:
                insight = "Low visual attention detected across the session."
                recommendation = "Introduce a quick poll, activity, or short break to re-engage students."
            else:
                insight = "Moderate classroom engagement; students are attentive but quiet."
                recommendation = "Encourage open discussion or group Q&A to boost verbal participation."

            return {
                "insight": insight,
                "recommendation": recommendation
            }