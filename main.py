import wave

import pyaudio

import model

currentACTIVEKEYS = model.controlcenter.currentACTIVEKEYS

p = pyaudio.PyAudio()

buttonActive = False


def saveaudio(filename, rate, channels, format, Rawdatabytes):
    print("saving")
    wf = wave.open(filename, "wb")
    wf.setnchannels(channels)
    wf.setframerate(rate)
    wf.setsampwidth(format)
    wf.writeframes(Rawdatabytes)
    wf.close()


def audiocapture(stream, fs):
    global buttonActive
    audioframes = []
    buttonActive = ";" in currentACTIVEKEYS
    while buttonActive:
        buttonActive = ";" in currentACTIVEKEYS

        data = stream.read(1024)
        audioframes.append(data)

    Rawbytes = b"".join(audioframes)
    return Rawbytes


fs = 44100
stream = p.open(rate=fs, channels=2, format=pyaudio.paInt16, input=True)

while True:
    buttonActive = ";" in currentACTIVEKEYS
    rawdata = audiocapture(stream=stream, fs=fs)
    if len(rawdata) > 0:
        saveaudio("useraudio.mp3", rate=fs, channels=2, format=2, Rawdatabytes=rawdata)
        print("running model")
        model.modelcenter()
