"""Winbro F50 đỏ hồng. Export two local sound mixes with identical picture."""
from pathlib import Path
import subprocess as sp
import sys
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from studio import audio, beat
from studio.media import FPS, SR, master, mono, picture, save

WORK = HERE.parents[3]/'.work'
FACE = HERE/'source/01-mat/IMG_3336.MOV'
HAND = HERE/'source/03-pov/IMG_3380.MOV'
FEET = HERE/'source/04-len-chan/IMG_3389.MOV'
END = 570

# Start frame on the timeline, camera, 30 fps source frame, playback speed.
SHOTS = [
    (0, FACE, 612, 1),
    (46, FEET, 67, 1),
    (78, FACE, 690, 1),
    (110, HAND, 42, 1),
    (159, HAND, 999, 1),
    (199, HAND, 1101, 1),
    (240, HAND, 1417, 1),
    (273, HAND, 1497, 1.2),
    # Skip the frames where the shoe swings out of view on release.
    (299, HAND, 1540, 1),
    (321, HAND, 1579, 1),
    (352, FEET, 325, 1),
    (419, FEET, 472, 1),
    (450, FACE, 4356, 1),
]
# Timeline frame, start and end seconds of IMG_3336, gain and fade.
LINES = [
    (0, 20.4, 25.70, 0, .035),
    (159, 49.26, 51.935, -.8, .048),
    (240, 69.36, 72.015, 0, .035),
    (321, 118.02, 122.28, 0, .045),
    (450, 145.2, 149.2, 0, .055),
]


def speech():
    # Soften "tốt", match the closer mic on "đặc biệt", lift "anh em nhá".
    times = [0, 1.38, 1.55, 2.72, 2.90, 9.25, 9.33, 9.45, 9.54, 10.65,
             10.70, 12.24, 12.50, 13.84, 14.05, 14.87, 15, 16.87, 16.93, 17.02, 17.12]
    gains = [0, 0, 1.6, 1.6, 0, 0, -4, -4, 0, 0,
             -2.4, -2.4, 0, 0, 4.5, 4.5, 0, 0, -1.5, -1.5, 0]
    return audio.voice(FACE, LINES, END, times, gains)


def music(v):
    chords = [(35,[62,66,69,73]), (31,[59,62,66,69]),
              (38,[61,64,66,69]), (33,[59,61,64,69])]
    curve = ([0, 1.38, 1.53, 3.50, 3.67, 14.78, 15, 18.21, 18.49, 18.98],
             [.75, .75, .92, .92, 1, 1, .62, .62, 1, 0])
    pulse = .54
    bed = beat.score(SR, len(v), pulse, .44, chords, 8, 27, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.43, 1.53, 14.8, 15], [4, 4, -.6, -.6, 1])


def effects(bed):
    floor = mono(FEET, "-af", "highpass=f=70,lowpass=f=550:p=2,lowpass=f=700:p=2")
    for frame, source, hits in [(46, 67, [2.58, 3.10]), (352, 325, [11.22, 11.60, 12.02]),
                                (419, 472, [16.24, 16.68])]:
        for peak in hits:
            i = round(((frame-source)/FPS + peak - .05)*SR)
            hit = floor[round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.056*hit*np.hanning(len(hit))**.65/max(.04, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(110, .031), (300, .023)]:
        i = frame*SR//FPS - abs(swish).argmax()
        bed[i:i+len(swish)] += (gain*swish/abs(swish).max())[:, None]


def grade(path):
    if path == FACE:
        return "eq=brightness=.017:contrast=1.022:saturation=.944"
    if path == HAND:
        return "eq=brightness=.012:contrast=1.016:saturation=.924"
    return "eq=contrast=1.015:saturation=.935"


if __name__ == '__main__':
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as folder:
        tmp = Path(folder)
        v = speech()
        bed = music(v)
        effects(bed)
        master(tmp, v[:, None]+bed)
        sp.run(['node', HERE/'captions.cjs', tmp, str(END)], check=True)
        picture(tmp, SHOTS, END, grade, "if(between(n,160,321),124,1200)")
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'F50-do-hong-B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'F50-do-hong-A.mp4')
