class RecommendationsEngine:
    def generate_realtime_recommendations(self, session_status: dict):
        """
        Rule-based recommendations for immediate feedback.
        Input: Session status dict (people, emotions, attention)
        Output: List of { type: 'alert'|'warning'|'info', message: str }
        """
        recs = []

        avg_att = 0
        people = session_status.get('people', [])
        if people:
            avg_att = sum(p.get('attention', 0) for p in people) / len(people)

            for p in people:
                if p.get('attention', 100) < 40:
                    recs.append({
                        'type': 'alert',
                        'message': f"Student {p.get('id', 'Unknown')} is distracted ({p.get('attention', 0)}%)."
                    })

        if len(people) > 2 and avg_att < 60:
            recs.append({
                'type': 'warning',
                'message': f"Overall class attention is low ({round(avg_att, 1)}%). Consider an interactive activity."
            })

        noise_db = session_status.get('noise_db', -50)
        if noise_db > -20:
            recs.append({
                'type': 'warning',
                'message': "High background noise detected in classroom."
            })

        if people and avg_att >= 80 and not recs:
            recs.append({
                'type': 'info',
                'message': "High classroom engagement detected. Maintain current teaching pace."
            })

        return recs