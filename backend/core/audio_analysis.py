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
                y = np.asarray(audio_data, dtype=np.float32)

            if len(y) == 0:
                return None

            # 1. Calculate RMS energy & Decibels (Noise level)
            rms = float(np.sqrt(np.mean(y ** 2)))
            db = float(20 * np.log10(rms + 1e-6))

            # 2. Speech vs Silence detection via frame energy
            frame_length = 512
            hop_length = 256
            frames = [y[i:i+frame_length] for i in range(0, len(y) - frame_length + 1, hop_length)]
            if frames:
                rms_frames = np.array([np.sqrt(np.mean(f ** 2)) for f in frames])
                active_frames = np.sum(rms_frames > 0.01)
                speech_ratio = float(active_frames / len(rms_frames))
            else:
                speech_ratio = 0.0

            # 3. Sound activity pattern / Zero Crossing Rate
            zcr = float(np.mean(np.abs(np.diff(np.sign(y)))) / 2.0) if len(y) > 1 else 0.0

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