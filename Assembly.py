import assemblyai as aai
import time

start = time.time()

aai.settings.api_key = "use your api key" # use your api key

transcriber = aai.Transcriber()

config = aai.TranscriptionConfig(speaker_labels=True)
audio=r"your file path"#use the path of audio file in your file manager
result = transcriber.transcribe(audio, config)


chat_history = {}

for utterance in result.utterances:
    spk = f"Speaker_{utterance.speaker}"
    text = utterance.text

    if spk not in chat_history:
        chat_history[spk] = []

    chat_history[spk].append(text)

# Print conversation history
filename = "full_transcript.txt"
with open(filename, "w", encoding="utf-8") as f:
    for speaker, messages in chat_history.items():
        f.write(f"--- {speaker} ---\n")
        for msg in messages:
            f.write(msg + "\n")
        f.write("\n")  # blank line between speakers

# Display the content of the file
print("File created successfully")

end = time.time()
time_taken_ms = (end - start)
print("Time taken: {:.2f} sec".format(time_taken_ms))
