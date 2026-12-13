import librosa
import numpy as np
import os

class AudioAnalyzer:
    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate

    def analyze_audio_chunk(self, audio_data):
        """
        Analyzes raw audio bytes/array:
        1. Noise level (decibels)
        2. Speech vs silence ratio
        3. Sound activity patterns

        Returns engagement metrics
        """
        try:
            # Convert bytes to float32 numpy array if needed
            if isinstance(audio_data, bytes):
                # Assuming 16-bit PCM
                y = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32) / 32768.0
            else:
                y = audio_data

            if len(y) == 0:
                return None

            # 1. Calculate RMS energy & Decibels (Noise level)
            rms = float(np.sqrt(np.mean(y ** 2)))
            db = float(20 * np.log10(rms + 1e-6))

            # 2. Speech vs Silence detection via energy threshold
            frame_length = 512
            hop_length = 256
            rms_frames = librosa.feature.rms(y=y, frame_length=frame_length, hop_length=hop_length)[0]
            active_frames = np.sum(rms_frames > 0.01)
            speech_ratio = float(active_frames / len(rms_frames)) if len(rms_frames) > 0 else 0.0

            # 3. Sound activity pattern / Zero Crossing Rate
            zcr = float(np.mean(librosa.feature.zero_crossing_rate(y=y)))

            is_speaking = speech_ratio > 0.15 and db > -45.0

            return {
                "noise_db": round(db, 2),
                "rms_energy": round(rms, 4),
                "speech_ratio": round(speech_ratio, 2),
                "zero_crossing_rate": round(zcr, 4),
                "activity_detected": bool(is_speaking),
                "engagement_level": "High" if speech_ratio > 0.4 else ("Moderate" if is_speaking else "Low")
            }
        except Exception as e:
            print(f"Audio analysis error: {e}")
            return None