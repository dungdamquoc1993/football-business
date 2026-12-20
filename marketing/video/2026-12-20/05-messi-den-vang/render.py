"""XStars Nemeziz Messi 19 TF, đen vàng sọc cam. Export two local mixes."""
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
OPEN = HERE/'source/01-mat/IMG_3364.MOV'
CLOSE = HERE/'source/01-mat/IMG_3365.MOV'
UPPER = HERE/'source/02-thoai-chung/IMG_3341.MOV'
DETAIL = HERE/'source/02-thoai-chung/IMG_3343.MOV'
FIT = HERE/'source/02-thoai-chung/IMG_3339.MOV'
HAND = HERE/'source/03-pov/IMG_3375.MOV'
FEET = HERE/'source/04-len-chan/IMG_3387.MOV'
END = 743

# Timeline frame, camera, source frame at 30 fps, speed.
SHOTS = [
    (0, OPEN, 483, 1),
    (64, HAND, 84, 1),
    (120, FEET, 519, 1),
    (181, HAND, 682, 1),
    (226, HAND, 853, 1),
    (256, HAND, 484, 1),
    (327, FEET, 590, 1),
    (362, FEET, 302, 1),
    (421, HAND, 1324, 1),
    (472, HAND, 264, 1),
    (548, FEET, 950, 1),
    (577, FEET, 666, 1),
    (608, CLOSE, 39, 1),
]

# One complete opening take, including the address to the viewer.
LINES = [
    (OPEN, 0, 16.10, 22.12, -6.2, .130),
    (UPPER, 181, 4.19, 6.69, -13.5, .046),
    (DETAIL, 256, 4.04, 7.65, -13.5, .060),
    (FIT, 362, 11.49, 13.22, -15.5, .060),
    (DETAIL, 421, 22.18, 27.96, -13.5, .060),
    (CLOSE, 608, 1.30, 5.80, -6.4, .22),
]


def speech(tmp):
    # Time within each line, gain in dB.
    rides = [
        ([0, 1.63, 1.72, 1.82, 1.95, 2.8, 2.91, 3.08, 3.21, 3.55, 3.64, 3.77, 3.94],
         [0, 0, -1, -1, 0, 0, -2, -2, 0, 0, -2, -2, 0]),
        ([0, 1.74, 1.9, 2.27, 2.47], [0, 0, -1.5, -1.5, 0]),
        ([0, 2.32, 2.42, 2.65, 2.79], [0, 0, -1.8, -1.8, 0]),
        ([0, .9, .99, 1.1, 1.23], [0, 0, -2.5, -2.5, 0]),
        ([0, 1.23, 1.31, 1.48, 1.62, 3.44, 3.55, 3.9, 4.07, 4.78, 4.88, 4.99, 5.17],
         [0, 0, -3, -3, 0, 0, -1, -1, 0, 0, -1, -1, 0]),
        ([0, .74, .85, 1.13, 1.3, 3.5], [0, 0, -1.5, -1.5, 0, .6]),
    ]
    voice = np.zeros(END*SR//FPS)
    for (path, *line), (times, gains) in zip(LINES, rides, strict=True):
        clip = audio.voice(path, [line], END, np.array(times)+line[0]/FPS, gains)
        if path in (OPEN, CLOSE):
            clip = audio.peak_eq(clip, 1100, .85, -2.1)
            clip = audio.peak_eq(clip, 5300, .8, 2.1)
        elif path == FIT:
            # Bring the faster ball-feel take closer to the preceding delivery.
            clip = audio.peak_eq(clip, 6400, 1, -3)
            a = line[0]*SR//FPS
            b = a + round((line[2]-line[1])*SR)
            save(tmp/'fit.wav', clip[a:b])
            fit = mono(tmp/'fit.wav', '-af', 'atempo=0.922')
            assert a + len(fit) <= 421*SR//FPS
            clip[a:a+len(fit)] = fit*1.1
        else:
            clip = audio.peak_eq(clip, 2850, 1, 2.2)
        if path == CLOSE:
            # Keep the smile but fade the room in the gaps around the CTA.
            t = np.arange(len(clip))/SR - line[0]/FPS + line[1]
            clip *= .835*np.interp(t, [1.30, 1.38, 5.21, 5.38], [0, 1, 1, 0])
        voice += clip
    return voice


def music(v):
    chords = [(33,[55,59,60,64]), (29,[52,55,57,60]),
              (36,[55,60,64,67]), (31,[53,57,59,62])]
    curve = ([0, 1.95, 2.13, 3.83, 4, 20.03, 20.27, 23.96, 24.07, 24.75],
             [.7, .7, .91, .91, 1, 1, .62, .62, .94, 0])
    pulse = 17.35/30
    bed = beat.score(SR, len(v), pulse, 12/30, chords, 10, 34, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.42, 1.57, 20.03, 20.27], [4, 4, -.6, -.6, 1])


def effects(bed):
    floor = mono(FEET, "-af", "highpass=f=65,lowpass=f=340:p=2,lowpass=f=480:p=2")
    hits = {120: [17.98, 18.88], 327: [20.34, 20.72], 362: [10.56, 11.72],
            548: [31.72, 32.10, 32.46], 577: [22.44, 22.78]}
    for frame, path, source, rate in SHOTS:
        for peak in hits.get(frame, []):
            i = round((frame/FPS + (peak-source/FPS)/rate - .05)*SR)
            hit = floor[round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.05*hit*np.hanning(len(hit))**.65/max(.02, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(64, .020), (548, .023)]:
        i = frame*SR//FPS - abs(swish).argmax()
        bed[i:i+len(swish)] += (gain*swish/abs(swish).max())[:, None]


def grade(path):
    if path in (OPEN, CLOSE):
        return "eq=brightness=.012:contrast=1.018:saturation=.95"
    return "eq=brightness=.012:contrast=1.012:saturation=.93"


if __name__ == '__main__':
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as folder:
        tmp = Path(folder)
        v = speech(tmp)
        bed = music(v)
        effects(bed)
        master(tmp, v[:, None]+bed)
        sp.run(['node', HERE/'captions.cjs', tmp, str(END)], check=True)
        caption_y = "if(between(n,182,327)+between(n,422,472),96,if(lte(n,120)+between(n,473,548),1256,1200))"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-den-vang-V2B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-den-vang-V2A.mp4')
