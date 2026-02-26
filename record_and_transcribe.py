import sounddevice as sd
from scipy.io.wavfile import write
import whisper
import pyttsx3

# -------- TTS engine --------
engine = pyttsx3.init()
engine.setProperty("rate", 150)   # optional
engine.setProperty("volume", 1.0)

# -------- Audio settings --------
FREQ = 44100
DURATION = 5  # seconds
FILENAME = "input.wav" #name of the file that is created
MIC_INDEX = 1  # index number for main microphone. List devices using print(sd.query_devices()) to find correct index

# -------- Record audio --------
while True:
    #Record WAV
    print("Recording...")
    recording = sd.rec(
        int(DURATION * FREQ),
        samplerate=FREQ,
        channels=1,
        dtype='int16',
        device=MIC_INDEX
    )
    sd.wait()

    #Save WAV
    write(FILENAME, FREQ, recording) #create the file and data
    print("Recording saved.")

    # -------- Transcribe --------
    print("Transcribing...")
    model = whisper.load_model("base") #model type. Options: tiny, base, small, medium, and large
    result = model.transcribe(FILENAME) #transcribes the file we wrote

    print("You said:")
    print(result["text"]) #prints the result as text

    response = "Thanks for sharing"  # fill in before doing LLM response

    print("Chronos:", response)
    engine.say(response)
    engine.runAndWait()

    # Ask user if they want to record again
    cont = input("Record again? (Y/N): ").strip().upper()
    if cont != "Y":
        print("Session ended.")
        break