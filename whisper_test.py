import whisper

model = whisper.load_model("base") #model type. Options: Tiny, Base, Small, Medium, and Large
result = model.transcribe("recording.wav")

print(result["text"])