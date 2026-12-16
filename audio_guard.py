"""Keeps the desktop app from freezing when the audio device can't be opened.

Under WSL, SDL can block forever opening a stalled PulseAudio server, which leaves
a black window. We probe in a throwaway process and fall back to SDL's silent
"dummy" audio driver if the probe doesn't finish in time.
"""
import os
import platform
import subprocess
import sys
from pathlib import Path

PROBE_TIMEOUT = 5
# The hang only shows once the window exists, so the probe has to create one too.
_PROBE = (
    "import kivy.core.window;"
    "from kivy.core.audio import SoundLoader;"
    "SoundLoader.load(r'{wav}')"
)


def _is_wsl():
    return "microsoft" in platform.release().lower()


def audio_hangs():
    wav = Path(__file__).parent / "sounds" / "short_beep.wav"
    try:
        subprocess.run([sys.executable, "-c", _PROBE.format(wav=wav)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       timeout=PROBE_TIMEOUT)
    except subprocess.TimeoutExpired:
        return True
    except OSError:
        return False
    return False


def silence_if_audio_hangs():
    if "SDL_AUDIODRIVER" in os.environ or not _is_wsl():
        return
    if audio_hangs():
        os.environ["SDL_AUDIODRIVER"] = "dummy"
        print("Audio device did not respond; running without sound.")
