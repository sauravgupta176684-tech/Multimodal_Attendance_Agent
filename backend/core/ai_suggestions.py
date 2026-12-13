import os
try:
    from groq import Groq
except Exception:
    Groq = None

class AISuggestionEngine:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY", "")
        self.client = Groq(api_key=self.api_key) if (Groq and self.api_key) else None

    def generate_suggestions(self, session_data: dict):
        """
        Generates actionable teaching suggestions based on fused multimodal session data.
        """
        prompt = (
            f"Based on this classroom multimodal fusion data, suggest 2-3 brief teaching actions:\n"
            f"Present Students: {session_data.get('present_count', 0)}, "
            f"Visual Attention: {session_data.get('attention_score', 0.5)}, "
            f"Speech Activity: {session_data.get('speech_ratio', 0.0)}, "
            f"Noise Level (dB): {session_data.get('noise_db', -45.0)}"
        )

        try:
            if not self.client:
                raise RuntimeError("Groq client not initialized")

            completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are an expert AI teaching assistant."},
                    {"role": "user", "content": prompt}
                ],
                model="llama3-8b-8192",
                temperature=0.7,
                max_tokens=200
            )

            response = completion.choices[0].message.content
            return self._parse_response(response)

        except Exception as e:
            print(f"AI Suggestion Error: {e}")
            return self._fallback_suggestions(session_data)

    def _parse_response(self, response: str):
        lines = [line.strip("-•* 123.") for line in response.splitlines() if line.strip()]
        return {
            "suggestions": lines[:3] if lines else ["Maintain current teaching flow."],
            "source": "llm"
        }

    def _fallback_suggestions(self, session_data: dict):
        attention = session_data.get("attention_score", 0.5)
        speech = session_data.get("speech_ratio", 0.0)
        suggestions = []

        if attention < 0.5:
            suggestions.append("Visual attention is dropping; try asking an interactive question or showing a visual example.")
        if speech < 0.15:
            suggestions.append("Classroom discussion is low; initiate a quick 2-minute peer discussion or Q&A.")
        if not suggestions:
            suggestions.append("Engagement levels are balanced; continue at the current pace.")

        return {
            "suggestions": suggestions,
            "source": "rule_based_fallback"
        }