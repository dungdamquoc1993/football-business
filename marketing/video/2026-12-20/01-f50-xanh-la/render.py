"""Render the green F50 review from local MOVs. See README for dependencies."""
import sys
import subprocess as sp
import tempfile
from pathlib import Path

import numpy as np
from beat import score

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"
FACE = SRC / "01-mat/IMG_3335.MOV"
HAND = SRC / "03-pov/IMG_3379.MOV"
FEET = SRC / "04-len-chan/IMG_3390.MOV"
WORK = HERE.parents[3] / ".work"
sys.path.insert(0, str(HERE.parent))
from studio.media import FPS, SR, master, mono, picture, save

END = 528
# Timeline frame, camera, source frame at 30 fps, playback speed.
SHOTS = [
    (0, FACE, 80, 1),
    (48, FEET, 76, 1),
    (83, FACE, 163, 1),
    (118, HAND, 165, 1),
    (175, HAND, 921, 1),
    (236, HAND, 1267, 1.4),
    (283, HAND, 1390, 1),
    (325, FEET, 255, 1),
    (377, FEET, 407, 1),
    (411, FACE, 3760, 1),
]
# Original speech only. Short fades avoid clicks at the syllable splice.
LINES = [
    (0, 80/30, 8.46, 0, .024),
    (175, 13.965, 14.595, -.7, .048),
    (194, 16.775, 18.12, -.5, .025),
    (236, 64.65, 67.59, 0, .025),
    (329, 102.62, 105.10, -1.1, .025),
    (411, 3760/30, 129.18, -1.5, .025),
]


def sound(tmp):
    src = mono(FACE)
    dlg = np.zeros(END*SR//FPS)
    for frame, start, stop, db, fade in LINES:
        s = src[round(start*SR):round(stop*SR)].copy()
        s[:480] *= np.linspace(0, 1, 480)
        n = round(fade*SR)
        s[-n:] *= np.linspace(1, 0, n)**1.5
        i = frame*SR//FPS
        dlg[i:i+len(s)] += s*10**(db/20)
    save(tmp/"raw.wav", dlg)
    speech = mono(tmp/"raw.wav", "-af",
                  "highpass=f=85,equalizer=f=340:t=q:w=1:g=-1.8,equalizer=f=3300:t=q:w=1:g=1.3,"
                  "acompressor=threshold=0.105:ratio=2.5:attack=7:release=105:makeup=1.4")
    bed = score(SR, len(dlg))
    add_effects(bed)
    master(tmp, speech[:, None]+bed)


def add_effects(bed):
    # Isolate the impacts, filtering out the sustained street noise above them.
    floor = mono(FEET, "-af", "highpass=f=70,lowpass=f=550:p=2,lowpass=f=700:p=2")
    for frame, start in [(48, 76/30), (325, 8.5), (377, 407/30)]:
        for step in [2.70, 3.16, 3.61, 9.04, 9.32, 9.98, 13.78, 14.29]:
            dt = step-start
            if 0 <= dt <= {48: 1.16, 325: 1.72, 377: 1.12}[frame]:
                i = int((frame/FPS+dt-.05)*SR)
                hit = floor[int((step-.05)*SR):int((step+.15)*SR)]
                bed[i:i+len(hit)] += (.060*hit*np.hanning(len(hit))**.65 /
                                      max(.04, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(118, .032), (304, .025)]:
        i = frame*SR//FPS - abs(swish).argmax()
        bed[i:i+len(swish)] += (gain*swish/abs(swish).max())[:, None]


def grade_for(path):
    if path == FACE:
        return "eq=brightness=0.016:contrast=1.025:saturation=0.96"
    return "eq=contrast=1.018:saturation=0.97,huesaturation=colors=r+m:saturation=-0.48"


if __name__ == "__main__":
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as scratch:
        tmp = Path(scratch)
        sound(tmp)
        sp.run(["node", HERE/"captions.cjs", tmp, str(END)], check=True)
        picture(tmp, SHOTS, END, grade_for, "if(between(n,261,325),134,1200)")
        (tmp/"review.mp4").replace(HERE/"F50-xanh-la-v1.mp4")
