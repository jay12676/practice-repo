import whisper
import sounddevice as sd
import numpy as np

model = whisper.load_model("base")

def record_and_transcribe(duration=10):
    fs = 16000
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    
    audio = audio.flatten()
    if np.max(np.abs(audio)) > 0:
        audio = audio / np.max(np.abs(audio))  # normalize audio to [-1,1]
    else:
        return ""  # no sound detected

    result = model.transcribe(audio, fp16=False, language="en")
    return result["text"].strip()
