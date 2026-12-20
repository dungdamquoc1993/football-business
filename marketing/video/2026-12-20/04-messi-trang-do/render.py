"""XStars Nemeziz Messi 19 TF, trắng đỏ. Export two local mixes."""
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
OPEN = HERE/'source/01-mat/IMG_3358.MOV'
CLOSE = HERE/'source/01-mat/IMG_3359.MOV'
UPPER = HERE/'source/02-thoai-chung/IMG_3341.MOV'
DETAIL = HERE/'source/02-thoai-chung/IMG_3343.MOV'
FIT = HERE/'source/02-thoai-chung/IMG_3339.MOV'
HAND = HERE/'source/03-pov/IMG_3377.MOV'
FEET = HERE/'source/04-len-chan/IMG_3388.MOV'
END = 799

# Timeline frame, camera, source frame at 30 fps, speed.
SHOTS = [
    (0, OPEN, 552, 1),
    (54, FEET, 78, 1),
    (99, HAND, 1421, 1),
    (170, HAND, 178, 1),
    (215, HAND, 817, 1),
    (245, HAND, 472, 1),
    (274, HAND, 588, 1),
    (316, FEET, 501, 1),
    (360, HAND, 1160, 1),
    (411, HAND, 227, 1),
    (458, FEET, 259, 1),
    (487, FEET, 317, 1),
    (542, FEET, 181, 1),
    (602, FEET, 414, 1),
    (658, CLOSE, 32, 1),
]

# Timeline frame, in and out seconds, gain, fade. Preserve full feature takes.
LINES = [
    (OPEN, 0, 18.4, 24, -4.6, .05),
    (UPPER, 170, 4.19, 6.69, -13.5, .046),
    (DETAIL, 245, 4.04, 7.65, -13.5, .060),
    (DETAIL, 360, 22.18, 27.96, -13.5, .060),
    (FIT, 542, 54.64, 58.18, -16.3, .060),
    (CLOSE, 658, 32/30, 5.75, -6.2, .22),
]


def speech():
    # Time within each line, gain in dB. Ease the loud "ngay" and "vô cùng".
    rides = [
        ([0, 4.53, 4.64, 4.89, 5.03], [0, 0, -2.2, -2.2, 0]),
        ([0, 1.74, 1.9, 2.27, 2.47], [0, 0, -1.5, -1.5, 0]),
        ([0, 2.32, 2.42, 2.65, 2.79], [0, 0, -1.8, -1.8, 0]),
        ([0, 1.23, 1.31, 1.48, 1.62, 3.44, 3.55, 3.9, 4.07, 4.78, 4.88, 4.99, 5.17],
         [0, 0, -3, -3, 0, 0, -1, -1, 0, 0, -1, -1, 0]),
        ([0, 1.12, 1.24, 1.55, 1.73], [0, 0, -2, -2, 0]),
        ([0, 1.1, 1.19, 1.56, 1.71, 3.5], [0, 0, -2, -2, 0, 1]),
    ]
    voice = np.zeros(END*SR//FPS)
    for (path, *line), (times, gains) in zip(LINES, rides, strict=True):
        clip = audio.voice(path, [line], END, np.array(times)+line[0]/FPS, gains)
        if path in (OPEN, CLOSE):
            clip = audio.peak_eq(clip, 1100, .85, -2.1)
            clip = audio.peak_eq(clip, 5300, .8, 2.1)
        elif path == FIT:
            clip = audio.peak_eq(clip, 6400, 1, -2)
        else:
            clip = audio.peak_eq(clip, 2850, 1, 2.2)
        if path == CLOSE:
            # Keep the smile but fade the room in the gaps around the CTA.
            t = np.arange(len(clip))/SR - line[0]/FPS + line[1]
            clip *= np.interp(t, [1.10, 1.16, 5.40, 5.57], [0, 1, 1, 0])
        voice += clip
    return voice


def music(v):
    chords = [(36,[58,62,63,67]), (32,[55,58,60,63]),
              (39,[58,62,65,67]), (34,[56,60,62,65])]
    curve = ([0, 1.35, 1.6, 3.15, 3.3, 21.7, 21.94, 25.95, 26.12, 26.61],
             [.7, .7, .91, .91, 1, 1, .62, .62, .94, 0])
    pulse = 17/30
    bed = beat.score(SR, len(v), pulse, 14/30, chords, 11, 38, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.43, 1.56, 21.7, 21.94], [4, 4, -.6, -.6, 1])


def effects(bed):
    # The camera track includes voices. Use only isolated low impacts.
    floor = mono(FEET, "-af", "highpass=f=65,lowpass=f=260:p=2,lowpass=f=320:p=2")
    hits = {54: [2.66], 316: [17.54, 17.94], 487: [10.82, 11.58, 12],
            542: [6.28, 7.14], 602: [13.92, 14.58, 15.4]}
    for frame, path, source, rate in SHOTS:
        for peak in hits.get(frame, []):
            i = round((frame/FPS + (peak-source/FPS)/rate - .05)*SR)
            hit = floor[round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.05*hit*np.hanning(len(hit))**.65/max(.02, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(99, .029), (405, .024)]:
        i = frame*SR//FPS - abs(swish).argmax()
        bed[i:i+len(swish)] += (gain*swish/abs(swish).max())[:, None]


def grade(path):
    if path in (OPEN, CLOSE):
        return "eq=brightness=.012:contrast=1.018:saturation=.95"
    return "eq=brightness=.008:contrast=1.018:saturation=.93"


if __name__ == '__main__':
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as folder:
        tmp = Path(folder)
        v = speech()
        bed = music(v)
        effects(bed)
        master(tmp, v[:, None]+bed)
        sp.run(['node', HERE/'captions.cjs', tmp, str(END)], check=True)
        caption_y = "if(between(n,275,316)+between(n,361,411),124,1200)"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-trang-do-B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-trang-do-A.mp4')
