import time


class EngagementScorer:
    def __init__(self, visual_weight=0.6, audio_weight=0.4):
        self.visual_weight = visual_weight
        self.audio_weight = audio_weight
        self.history = []

    def compute_score(self, vision_metrics: dict, audio_metrics: dict) -> dict:
        """
        Fuses visual and audio signals into an interpretable engagement score (0-100)
        and records temporal history for session analytics.
        """
        # Visual factors: presence & attention (normalized 0.0 to 1.0)
        present_count = vision_metrics.get("present_count", 0)
        total_students = max(vision_metrics.get("total_students", 1), 1)
        presence_ratio = min(present_count / total_students, 1.0)
        attention_score = float(vision_metrics.get("attention_score", presence_ratio))
        visual_component = (0.5 * presence_ratio) + (0.5 * attention_score)

        # Audio factors: speech ratio & activity intensity (normalized 0.0 to 1.0)
        speech_ratio = float(audio_metrics.get("speech_ratio", 0.0))
        activity_bonus = 0.2 if audio_metrics.get("activity_detected", False) else 0.0
        audio_component = min(speech_ratio + activity_bonus, 1.0)

        # Weighted multimodal engagement score (0 to 100)
        raw_score = (self.visual_weight * visual_component) + (self.audio_weight * audio_component)
        engagement_score = round(min(max(raw_score * 100, 0.0), 100.0), 2)

        if engagement_score >= 70:
            level = "High"
        elif engagement_score >= 40:
            level = "Moderate"
        else:
            level = "Low"

        record = {
            "timestamp": time.time(),
            "engagement_score": engagement_score,
            "engagement_level": level,
            "visual_component": round(visual_component * 100, 2),
            "audio_component": round(audio_component * 100, 2),
        }
        self.history.append(record)
        return record

    def get_temporal_profile(self) -> list:
        """Returns time-series engagement scores across session intervals."""
        return self.history