"""Génère 5 petits extraits WAV (mélodies synthétiques) pour l'émission d'exemple, dans assets/exemples/."""
import math, os, struct, wave

SORTIE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "exemples")
os.makedirs(SORTIE, exist_ok=True)
FS = 8000
NOTES = {"do": 261.6, "re": 293.7, "mi": 329.6, "fa": 349.2, "sol": 392.0, "la": 440.0, "si": 493.9, "do2": 523.3}
MELODIES = [
    "do mi sol do2 sol mi do mi",
    "sol sol la sol do2 si sol sol",
    "mi re do re mi mi mi re",
    "do do sol sol la la sol fa",
    "la si do2 si la sol mi sol",
]


def ecrire(i, melodie, duree=6.0):
    notes = melodie.split()
    pas = duree / len(notes)
    data = bytearray()
    for n in notes:
        f = NOTES[n]
        for k in range(int(pas * FS)):
            env = min(1, k / 200, (int(pas * FS) - k) / 400)
            v = 0.45 * env * (1 if math.sin(2 * math.pi * f * k / FS) >= 0 else -1) * 0.6 + 0.2 * env * math.sin(2 * math.pi * f * 2 * k / FS)
            data.append(max(0, min(255, int(128 + 100 * v))))
    with wave.open(os.path.join(SORTIE, "extrait-%d.wav" % i), "wb") as w:
        w.setnchannels(1); w.setsampwidth(1); w.setframerate(FS); w.writeframes(bytes(data))


for i, m in enumerate(MELODIES, 1):
    ecrire(i, m)
print("Extraits d'exemple écrits dans", SORTIE)
