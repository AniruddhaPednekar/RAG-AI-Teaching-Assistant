import whisper
import json

model = whisper.load_model("small",device="cuda")

result = model.transcribe(audio = "audios/1_Introduction to Programming _ Python.mp3",
                          language = "hi",
                          task = "translate",
                          fp16 = True,
                          word_timestamps = False
                          )

chunks = []
for segment in result["segments"]:
    chunks.append({
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"]
    })
print(chunks)

with open("output.json","w") as f:
    json.dump(chunks,f)