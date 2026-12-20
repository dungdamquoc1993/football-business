"""XStars Nemeziz Messi 19 TF, xanh biển trắng. Export two local mixes."""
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
OPEN = HERE/'source/01-mat/IMG_3366.MOV'
CLOSE = HERE/'source/01-mat/IMG_3368.MOV'
UPPER = HERE/'source/02-thoai-chung/IMG_3341.MOV'
DETAIL = HERE/'source/02-thoai-chung/IMG_3343.MOV'
HAND = HERE/'source/03-pov/IMG_3373.MOV'
FEET = HERE/'source/04-len-chan/IMG_3386.MOV'
END = 792

# Timeline frame, camera, source frame at 30 fps, speed.
SHOTS = [
    (0, OPEN, 282, 1),
    (45, FEET, 148, 1),
    (111, HAND, 1328, 1),
    (180, HAND, 551, 1),
    (255, HAND, 791, 1),
    (326, FEET, 461, 1),
    (370, HAND, 1100, 1),
    (421, HAND, 337, 1),
    (494, FEET, 754, 1),
    (553, FEET, 342, 1),
    (668, CLOSE, 226, 1),
]

# Timeline frame, in and out seconds, gain, fade. Opening is one continuous take.
LINES = [
    (OPEN, 0, 9.4, 15.37, -8.8, .12),
    (UPPER, 180, 4.19, 6.69, -13.5, .046),
    (DETAIL, 255, 4.04, 7.65, -13.5, .060),
    (DETAIL, 370, 22.18, 27.96, -12.8, .060),
    (DETAIL, 553, 38.63, 42.30, -12.5, .09),
    (CLOSE, 668, 226/30, 350/30, -8.4, .18),
]


def speech():
    # Time within each line, gain in dB.
    rides = [
        ([0, 1.47, 1.55, 1.67, 1.76, 3.6, 4, 4.95, 5.16, 5.29, 5.4],
         [0, 0, -1.5, -1.5, 0, 0, 1, 1, -1.6, -1.6, .7]),
        ([0, 1.74, 1.9, 2.27, 2.47], [0, 0, -1.5, -1.5, 0]),
        ([0, 2.32, 2.42, 2.65, 2.79], [0, 0, -1.8, -1.8, 0]),
        ([0, 1.23, 1.31, 1.48, 1.62, 3.44, 3.55, 3.9, 4.07, 4.78, 4.88, 4.99, 5.17],
         [0, 0, -3, -3, 0, 0, -1, -1, 0, 0, -1, -1, 0]),
        ([0, 1.63, 1.76, 1.87, 2, 2.20, 2.3, 2.94, 3.1],
         [0, 0, -1.6, -1.6, 0, 0, -2, -2, .6]),
        ([0, .85, .98, 1.27, 1.4, 2.93, 3.35], [0, 0, -1.4, -1.4, 0, 0, .6]),
    ]
    voice = np.zeros(END*SR//FPS)
    for (path, *line), (times, gains) in zip(LINES, rides, strict=True):
        clip = audio.voice(path, [line], END, np.array(times)+line[0]/FPS, gains)
        if path in (OPEN, CLOSE):
            clip = audio.peak_eq(clip, 1100, .85, -2.1)
            clip = audio.peak_eq(clip, 5300, .8, 2.1)
        else:
            clip = audio.peak_eq(clip, 2850, 1, 2.2)
        if path == CLOSE:
            # Keep the smile but fade the room in the gaps around the CTA.
            t = np.arange(len(clip))/SR - line[0]/FPS + line[1]
            clip *= np.interp(t, [7.54, 7.61, 11.38, 11.55], [0, 1, 1, 0])
        voice += clip
    return voice


def music(v):
    chords = [(38,[54,57,61,64]), (35,[54,57,59,62]),
              (31,[54,57,59,62]), (33,[52,59,61,64])]
    curve = ([0, 1.32, 1.5, 3.5, 3.7, 22.05, 22.27, 25.93, 26.06, 26.38],
             [.7, .7, .91, .91, 1, 1, .62, .62, .94, 0])
    pulse = 16.85/30
    bed = beat.score(SR, len(v), pulse, 11/30, chords, 11, 39, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.34, 1.5, 22.05, 22.27], [4, 4, -.6, -.6, 1])


def effects(bed):
    # Keep just the low impacts of the studs on the floor.
    floor = mono(FEET, "-af", "highpass=f=65,lowpass=f=320:p=2,lowpass=f=410:p=2")
    hits = {45: [5.62, 6.88], 326: [16.04, 16.48],
            494: [25.3, 25.72, 26.08, 26.52, 26.86],
            553: [11.74, 12.3, 12.7, 13.62, 14.16, 15.02]}
    for frame, path, source, rate in SHOTS:
        for peak in hits.get(frame, []):
            i = round((frame/FPS + (peak-source/FPS)/rate - .05)*SR)
            hit = floor[round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.05*hit*np.hanning(len(hit))**.65/max(.02, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(111, .024), (494, .020)]:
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
        caption_y = "if(between(n,181,326)+between(n,371,421),86,if(lte(n,45)+between(n,112,180)+between(n,422,494)+gte(n,554),1256,1200))"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-xanh-bien-B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-xanh-bien-A.mp4')
