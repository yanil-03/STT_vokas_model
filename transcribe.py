import os
import wave
import json
from vosk import Model, KaldiRecognizer

MODEL_PATH = "model/vosk-model-small-en-us-0.15"
INPUT_FILE = "input/sample.wav"
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def transcribe():
    print("Loading model...")
    model = Model(MODEL_PATH)

    wf = wave.open(INPUT_FILE, "rb")

    if wf.getnchannels() != 1:
        raise ValueError("Audio must be mono")

    rec = KaldiRecognizer(model, wf.getframerate())
    rec.SetWords(True)

    final_text = ""

    print("Transcribing...")

    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            final_text += result.get("text", "") + " "

    result = json.loads(rec.FinalResult())
    final_text += result.get("text", "")

    final_text = final_text.strip()

    # Save output
    output_path = os.path.join(OUTPUT_DIR, "transcription.txt")
    with open(output_path, "w") as f:
        f.write(final_text)

    print("\nTranscription Completed:")
    print(final_text)
    print(f"\nSaved at: {output_path}")

if __name__ == "__main__":
    transcribe()