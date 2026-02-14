import os
import time
import pygame

pygame.mixer.init()

AUDIO_BASE = "audio"

def play_audio(category, filename):
    path = os.path.join(AUDIO_BASE, category, filename)
    if not os.path.exists(path):
        return "ERROR:FILE_NOT_FOUND"

    pygame.mixer.music.load(path)
    pygame.mixer.music.set_volume(0.2)
    pygame.mixer.music.play()

    return "OK"


def stop_audio():
    pygame.mixer.music.fadeout(2000)