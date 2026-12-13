from core.audio_analysis import AudioAnalyzer
from core.engagement_scorer import EngagementScorer
from core.llm_insights import InsightGenerator
from core.ai_suggestions import AISuggestionEngine
from core.teacher_profiles import TeacherProfileService
from core.recommendations_engine import RecommendationsEngine
from core.analytics_service import AnalyticsService


def run_multimodal_pipeline():
    """End-to-end verification pipeline integrating Vision, Audio, AI, and Analytics modules."""
    audio_analyzer = AudioAnalyzer()
    scorer = EngagementScorer()
    insight_gen = InsightGenerator()
    suggestion_engine = AISuggestionEngine()
    rec_engine = RecommendationsEngine()
    teacher_service = TeacherProfileService()
    analytics_service = AnalyticsService()

    # Simulated live session metrics
    vision_metrics = {"present_count": 2, "total_students": 2, "attention_score": 0.85}
    audio_metrics = {"speech_ratio": 0.45, "activity_detected": True, "noise_db": -44.0}

    score_data = scorer.compute_score(vision_metrics, audio_metrics)
    session_data = {
        "attendance_count": vision_metrics["present_count"],
        "present_count": vision_metrics["present_count"],
        "attention_score": vision_metrics["attention_score"],
        "audio_engagement": "Moderate",
        "speech_ratio": audio_metrics["speech_ratio"],
        "noise_db": audio_metrics["noise_db"],
    }

    insights = insight_gen.generate_classroom_insight(session_data)
    suggestions = suggestion_engine.generate_suggestions(session_data)
    realtime_recs = rec_engine.generate_realtime_recommendations({
        "people": [{"id": 1, "attention": 88}, {"id": 3, "attention": 82}],
        "noise_db": audio_metrics["noise_db"],
    })
    teacher_profile = teacher_service.get_profile("T001")
    trends = analytics_service.get_session_trends(session_id=1)

    return {
        "score": score_data,
        "insights": insights,
        "suggestions": suggestions,
        "realtime_recommendations": realtime_recs,
        "teacher_profile": teacher_profile,
        "session_trends": trends,
    }


if __name__ == "__main__":
    result = run_multimodal_pipeline()
    print("Multimodal Attendance & Engagement Pipeline Verified:")
    print(result)