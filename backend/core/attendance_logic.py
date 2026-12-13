import time
from datetime import datetime

class PresenceAttendanceTracker:
    def __init__(self, threshold_seconds=5):
        self.threshold_seconds = threshold_seconds
        self.presence_records = {}
        self.attendance_logs = []

    def update_presence(self, student_id):
        current_time = time.time()
        if student_id not in self.presence_records:
            self.presence_records[student_id] = {
                "first_seen": current_time,
                "last_seen": current_time,
                "accumulated_time": 0.0,
                "marked_present": False
            }
        else:
            record = self.presence_records[student_id]
            elapsed = current_time - record["last_seen"]
            if elapsed < 5.0:
                record["accumulated_time"] += elapsed
            record["last_seen"] = current_time

            if not record["marked_present"] and record["accumulated_time"] >= self.threshold_seconds:
                record["marked_present"] = True
                self.attendance_logs.append({
                    "student_id": student_id,
                    "status": "Present",
                    "duration": round(record["accumulated_time"], 2),
                    "timestamp": datetime.now().isoformat()
                })
        return self.presence_records[student_id]

    def get_attendance_logs(self):
        return self.attendance_logs