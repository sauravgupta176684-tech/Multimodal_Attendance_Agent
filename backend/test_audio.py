import sounddevice as sd
from core.audio_analysis import AudioAnalyzer

def run_live_audio():
    sample_rate = 16000
    analyzer = AudioAnalyzer(sample_rate=sample_rate)
    print("3 second ke liye kuch boliye, phir speaker par aapki awaaz sunayi degi...\n")

    # 3 second record karega
    recording = sd.rec(int(3 * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
    sd.wait()
    audio_chunk = recording.flatten()

    # Analysis print karega
    result = analyzer.analyze_audio_chunk(audio_chunk)
    print("Analysis Result:", result)

    # Aapki awaaz wapas speaker par bajayega
    print("Ab aapki awaaz sunayi de rahi hai...")
    sd.play(recording, sample_rate)
    sd.wait()
    print("Done!")

if __name__ == "__main__":
    run_live_audio()