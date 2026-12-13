import cv2
from core.camera_service import CameraService
from core.face_detector import FaceDetector
from core.attendance_logic import PresenceAttendanceTracker

def run_vision_attendance():
    camera = CameraService(camera_id=0)
    detector = FaceDetector()
    tracker = PresenceAttendanceTracker(threshold_seconds=5)

    camera.start()
    print("Camera started! Press 'q' on the video window to quit.")

    while True:
        frame = camera.get_frame()
        if frame is None:
            print("Could not read frame from camera.")
            break

        detections = detector.process_frame(frame)

        for det in detections:
            x, y, w, h = det["bbox"]
            # Update presence for detected student
            record = tracker.update_presence("Student_1")
            status_text = f"Student_1 | {record['accumulated_time']:.1f}s"
            color = (0, 255, 0) if record["marked_present"] else (0, 165, 255)

            if record["marked_present"]:
                status_text += " [PRESENT]"

            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.putText(frame, status_text, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        cv2.imshow("Multimodal Attendance - Vision Module", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.stop()
    cv2.destroyAllWindows()
    print("\nFinal Attendance Logs:", tracker.get_attendance_logs())

if __name__ == "__main__":
    run_vision_attendance()