"""Make two level-matched voice mixes over the exact V1 picture."""
import tempfile
from pathlib import Path

from beat import score
from render import END, FACE, HERE, LINES, SR, WORK, add_effects, mono, save
from studio import audio

V1 = HERE / "F50-xanh-la-v1.mp4"


def voice():
    # Ride the quiet end of the hook and the accents in "upper", "ấn tượng" and the CTA.
    times = [0, 2.52, 2.70, 3.56, 3.68, 6.17, 6.27, 6.49, 6.60, 7.60, 7.90, 10.80,
             11, 12.50, 12.58, 12.69, 12.80, 13.50, 13.68, 15.48, 15.54, 15.70, 15.85]
    gains = [0, 0, 2.9, 2.9, 0, 0, -4, -4, 0, 0, 1, 1,
             0, 0, -3.5, -3.5, 0, 0, -.8, -.8, -2, -2, -.8]
    return audio.voice(FACE, LINES, END, times, gains)


def accompaniment(v):
    bed = audio.accompany(v, score(SR, len(v)), .43125,
                          [0, 1.55, 1.6, 13.4, 13.7], [4, 4, -.6, -.6, 1])
    add_effects(bed)
    return bed


def export(tmp, name, mix):
    audio.export(tmp, V1, HERE/name, mix, END)


if __name__ == '__main__':
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as folder:
        tmp = Path(folder)
        v = voice()
        bed = accompaniment(v)
        export(tmp, 'F50-xanh-la-v2a.mp4', v[:, None]+bed)
        # Lower the recorded voice by 0.81 semitones and restore its original duration.
        save(tmp/'warm.wav', v)
        lower = mono(tmp/'warm.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        export(tmp, 'F50-xanh-la-v2b.mp4', lower[:, None]+bed)
