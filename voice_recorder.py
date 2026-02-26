import sounddevice as sd
from scipy.io.wavfile import write #writes the audio file

# List devices using print(sd.query_devices()) to find correct index

# Select microphone index
sd.default.device = 1  # List indexed device

freq = 44100
duration = 5  # Length of recording in seconds

print("Recording...")
recording = sd.rec(
    int(duration * freq),
    samplerate=freq,
    channels=1,
    dtype='int16'
)
sd.wait()
print("Recording finished.")

write("recording.wav", freq, recording)