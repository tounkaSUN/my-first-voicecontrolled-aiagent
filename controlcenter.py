import subprocess
import time

from pynput import keyboard

Key = keyboard.Key

currentACTIVEKEYS = set()
KC = keyboard.Controller()


class appcontrol:
    def krunsearch(self):
        subprocess.run(
            [
                "qdbus6",
                "org.kde.krunner",
                "/App",
                "query",
                f"{self}",
            ]
        )
        time.sleep(0.3)
        KC.press(Key.enter)
        time.sleep(0.2)
        KC.release(Key.enter)

    def close_app(self, app):
        subprocess.run(["pkill", f"{app.lower()}]"])


def onpress(key):
    try:
        if key.char not in currentACTIVEKEYS:
            currentACTIVEKEYS.add(key.char)

    except AttributeError:
        if key not in currentACTIVEKEYS:
            currentACTIVEKEYS.add(key)


def onrelease(key):
    try:
        if key.char in currentACTIVEKEYS:
            currentACTIVEKEYS.remove(key.char)

    except AttributeError:
        if key in currentACTIVEKEYS:
            currentACTIVEKEYS.remove(key)


kb = keyboard.Listener(on_press=onpress, on_release=onrelease)
kb.start()
