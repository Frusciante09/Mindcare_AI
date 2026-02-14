import pyttsx3
import threading
import queue

engine = pyttsx3.init()
engine.setProperty("rate", 250)

speech_queue = queue.Queue()

def _voice_worker():
    while True:
        text = speech_queue.get()
        if text is None:
            break
        engine.say(text)
        engine.runAndWait()
        speech_queue.task_done()

threading.Thread(target=_voice_worker, daemon=True).start()

def speak(text):
    speech_queue.put(text)