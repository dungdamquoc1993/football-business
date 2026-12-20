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
END = 698

# Timeline frame, camera, source frame at 30 fps, speed.
SHOTS = [
    (0, OPEN, 696, 1),
    (29, HAND, 84, 1),
    (87, FEET, 524, 1),
    (136, HAND, 682, 1),
    (181, HAND, 853, 1),
    (211, HAND, 484, 1),
    (282, FEET, 590, 1),
    (317, FEET, 302, 1),
    (376, HAND, 1324, 1),
    (427, HAND, 264, 1),
    (503, FEET, 950, 1),
    (532, FEET, 666, 1),
    (563, CLOSE, 39, 1),
]

# Cover the colour-name edit with a turn towards the orange stripes.
LINES = [
    (OPEN, 0, 23.20, 24.18, -6, .022),
    (OPEN, 29, 24.687, 28.18, -6, .060),
    (UPPER, 136, 4.19, 6.69, -13.5, .046),
    (DETAIL, 211, 4.04, 7.65, -13.5, .060),
    (FIT, 317, 11.49, 13.22, -15.5, .060),
    (DETAIL, 376, 22.18, 27.96, -13.5, .060),
    (CLOSE, 563, 1.30, 5.80, -6.4, .22),
]


def speech(tmp):
    # Time within each line, gain in dB.
    rides = [
        ([0], [0]),
        ([0, .94, 1.03, 1.37, 1.5, 1.69, 1.76, 1.9, 2.07],
         [0, 0, -1.5, -1.5, 0, 0, -2, -2, 0]),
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
            assert a + len(fit) <= 376*SR//FPS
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
    curve = ([0, 1.32, 1.5, 2.73, 2.9, 18.53, 18.77, 22.46, 22.57, 23.25],
             [.7, .7, .91, .91, 1, 1, .62, .62, .94, 0])
    pulse = 18/30
    bed = beat.score(SR, len(v), pulse, 9/30, chords, 9, 31, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.32, 1.5, 18.53, 18.77], [4, 4, -.6, -.6, 1])


def effects(bed):
    floor = mono(FEET, "-af", "highpass=f=65,lowpass=f=340:p=2,lowpass=f=480:p=2")
    hits = {87: [17.98, 18.88], 282: [20.34, 20.72], 317: [10.56, 11.72],
            503: [31.72, 32.10, 32.46], 532: [22.44, 22.78]}
    for frame, path, source, rate in SHOTS:
        for peak in hits.get(frame, []):
            i = round((frame/FPS + (peak-source/FPS)/rate - .05)*SR)
            hit = floor[round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.05*hit*np.hanning(len(hit))**.65/max(.02, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(29, .025), (503, .023)]:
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
        caption_y = "if(between(n,137,282)+between(n,377,427),96,if(lte(n,87)+between(n,428,503),1256,1200))"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-den-vang-B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-den-vang-A.mp4')
