"""XStars Nemeziz Messi 19 TF, xanh than bạc sọc cam. Export two local mixes."""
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
OPEN = HERE/'source/01-mat/IMG_3370.MOV'
CLOSE = HERE/'source/01-mat/IMG_3371.MOV'
UPPER = HERE/'source/02-thoai-chung/IMG_3341.MOV'
DETAIL = HERE/'source/02-thoai-chung/IMG_3343.MOV'
FIT = HERE/'source/02-thoai-chung/IMG_3339.MOV'
HAND = HERE/'source/03-pov/IMG_3372.MOV'
FEET = HERE/'source/04-len-chan/IMG_3384.MOV'
SIDE = HERE/'source/04-len-chan/IMG_3383.MOV'
END = 814

# Timeline frame, camera, source frame at 30 fps, speed.
SHOTS = [
    (0, OPEN, 301, 1),
    (68, SIDE, 157, 1),
    (125, HAND, 19, 1),
    (222, HAND, 1714, 1),
    (252, HAND, 1321, 1),
    (323, FEET, 1135, 1),
    (367, HAND, 2342, 1),
    (423, HAND, 249, 1),
    (491, FEET, 816, 1),
    (550, FEET, 397, 1),
    (665, CLOSE, 268, 1),
]

# Timeline frame, in and out seconds, gain, fade. Keep both sentences in the hook.
LINES = [
    (OPEN, 0, 301/30, 15.88, -7.5, .16),
    (UPPER, 177, 4.19, 6.69, -13.5, .046),
    (DETAIL, 252, 4.04, 7.65, -13.5, .060),
    (DETAIL, 367, 22.18, 27.96, -12.8, .060),
    (FIT, 550, 54.64, 58.18, -16.3, .060),
    (CLOSE, 665, 268/30, 417/30, -8, .22),
]


def speech():
    # Time within each line, gain in dB.
    rides = [
        ([0, .46, .65, 1.54, 1.76, 3.14, 3.35, 4.33, 4.58, 5.13],
         [-2.6, -2.6, -.9, -.9, 0, 0, .7, .7, 0, .9]),
        ([0, 1.74, 1.9, 2.27, 2.47], [0, 0, -1.5, -1.5, 0]),
        ([0, 2.32, 2.42, 2.65, 2.79], [0, 0, -1.8, -1.8, 0]),
        ([0, 1.23, 1.31, 1.48, 1.62, 3.44, 3.55, 3.9, 4.07, 4.78, 4.88, 4.99, 5.17],
         [0, 0, -3, -3, 0, 0, -1, -1, 0, 0, -1, -1, 0]),
        ([0, 1.12, 1.24, 1.55, 1.73], [0, 0, -2, -2, 0]),
        ([0, .52, .77, 1.93, 2.13, 2.39, 2.57, 3.2, 3.8], [-1, -1, 0, 0, -1, -1, 0, .6, 1]),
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
            clip *= np.interp(t, [8.95, 9.01, 13.57, 13.75], [0, 1, 1, 0])
        voice += clip
    return voice


def music(v):
    chords = [(35,[54,57,61,62]), (31,[54,57,59,62]),
              (38,[54,57,61,64]), (33,[52,59,61,64])]
    curve = ([0, 1.88, 2.27, 4.04, 4.22, 21.91, 22.17, 26.55, 26.74, 27.11],
             [.71, .71, .93, .93, 1, 1, .63, .63, .93, 0])
    pulse = 17.3/30
    bed = beat.score(SR, len(v), pulse, 11/30, chords, 11, 38, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.92, 2.27, 21.92, 22.17], [3.6, 3.6, -.6, -.6, .8])


def effects(bed):
    floors = {path: mono(path, "-af", "highpass=f=65,lowpass=f=320:p=2,lowpass=f=410:p=2")
              for path in (FEET, SIDE)}
    hits = {68: [5.84, 6.32], 323: [38.56, 39.12],
            491: [27.54, 27.9, 28.24, 28.58, 28.96],
            550: [13.46, 14.04, 14.48, 15.32, 15.72, 16.04, 16.3]}
    for frame, path, source, rate in SHOTS:
        for peak in hits.get(frame, []):
            i = round((frame/FPS + (peak-source/FPS)/rate - .05)*SR)
            hit = floors[path][round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.05*hit*np.hanning(len(hit))**.65/max(.02, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(68, .023), (491, .021)]:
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
        caption_y = "if(between(n,69,222)+between(n,253,491)+between(n,551,665),70,1256)"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-xanh-than-B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-xanh-than-A.mp4')
