import sounddevice as sd
import numpy as np

fs = 16000
print("Speak now...")
audio = sd.rec(int(5 * fs), samplerate=fs, channels=1)
sd.wait()
print("Recording complete:", np.max(audio))
