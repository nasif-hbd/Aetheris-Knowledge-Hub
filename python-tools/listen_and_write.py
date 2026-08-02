"""
Listens to the microphone and writes down (prints + saves to a text file)
whatever the system hears, using Google's speech recognition API.

Usage:
    python listen_and_write.py
    python listen_and_write.py --output transcript.txt --once

Requires:
    pip install SpeechRecognition pyaudio
"""

import argparse
import datetime
import sys

import speech_recognition as sr


def transcribe_once(recognizer: sr.Recognizer, mic: sr.Microphone) -> str | None:
    with mic as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Write down what the system hears.")
    parser.add_argument("--output", default="transcript.txt", help="File to append recognized text to.")
    parser.add_argument("--once", action="store_true", help="Listen once and exit instead of looping.")
    args = parser.parse_args()

    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        print("Calibrating for ambient noise...")
        recognizer.adjust_for_ambient_noise(source)

    print("Ready. Press Ctrl+C to stop.")
    try:
        while True:
            text = transcribe_once(recognizer, mic)
            if text:
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                line = f"[{timestamp}] {text}"
                print(line)
                with open(args.output, "a", encoding="utf-8") as f:
                    f.write(line + "\n")
            if args.once:
                break
    except KeyboardInterrupt:
        print("\nStopped.")
        sys.exit(0)


if __name__ == "__main__":
    main()
