from TTS.api import TTS  
import sys
import os

if len(sys.argv) < 2:
    print("NO TEXT FOUND")
    sys.exit(1)

text= sys.argv[1]

if not text.strip():
    print("EMPTY TEXT")
    sys.exit(1)

SPEAKER = "voice_samples/sample1.wav"

if not os.path.exists(SPEAKER):
    print("SPEAKER wav NOT FOUND")
    sys.exit(1)

tts =TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2",
    gpu=False
)

tts.tts_to_file(
    text=text,
    speaker_wav=SPEAKER,
    language="en",
    file_path="output.wav"
)

print("ok")
