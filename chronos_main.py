import sounddevice as sd
from scipy.io.wavfile import write
import whisper
import pyttsx3
import ollama

# -------- TTS engine --------
engine = pyttsx3.init()
engine.setProperty("rate", 200)   # optional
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
    print(result["text"]) #prints the words as text

    response = ollama.chat(
        model='llama3.1',
        messages=[
            {'role': 'system', 'content': 'You are an assistant for those with anxiety.'}, # This will need to be adjusted to not be too friendly.
            {'role': 'user', 'content': result["text"]}
        ]
    )

    llm_reply = response["message"]["content"]

    print("Chronos:", llm_reply)
    engine.say(llm_reply)
    engine.runAndWait()

    # # Ask user if they want to record again
    # cont = input("Record again? (Y/N): ").strip().upper()
    # if cont != "Y":
    #     print("Session ended.")
    #     break