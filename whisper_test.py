import whisper
import sounddevice as sd
import numpy as np

model = whisper.load_model("base")

fs = 16000
duration = 6

print("Speak clearly now...")
audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
sd.wait()

audio = audio.flatten()
audio = audio / np.max(np.abs(audio))  # normalize

result = model.transcribe(audio, fp16=False, language="en")
print("You said:", result["text"])
