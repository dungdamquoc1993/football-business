"""XStars Nemeziz Messi 19 TF, trắng hồng. Export two local mixes."""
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
OPEN = HERE/'source/01-mat/IMG_3353.MOV'
CLOSE = HERE/'source/01-mat/IMG_3354.MOV'
UPPER = HERE/'source/02-thoai-chung/IMG_3341.MOV'
DETAIL = HERE/'source/02-thoai-chung/IMG_3343.MOV'
FIT = HERE/'source/02-thoai-chung/IMG_3339.MOV'
HAND = HERE/'source/03-pov/IMG_3376.MOV'
END = 818

# The entire middle is one white/pink shoe. Times are 30 fps frames.
SHOTS = [
    (0, OPEN, 942, 1),
    (87, HAND, 50, 1),     # side view, three silver stripes
    (163, HAND, 195, 1),   # turn to the pink sole on “màu hồng”
    (236, HAND, 912, 1),
    (281, HAND, 1001, 1),
    (311, HAND, 539, 1),   # lift the overlapping tongue
    (382, HAND, 633, 1),   # close around heel, turn to profile
    (417, HAND, 1462, 1),
    (471, HAND, 1255, 1),  # fold, then skip the static hold
    (496, HAND, 1381, 1),
    (541, HAND, 761, 1),
    (608, HAND, 268, 1),   # turn back out of the sole to the front
    (660, CLOSE, 330, 1),
]

# Take the full hook through “nổi bật”. Use ball feel in the absence of a fit shot.
LINES = [
    (OPEN, 0, 31.40, 39.25, -7.8, .14),
    (UPPER, 236, 4.19, 6.69, -13.5, .046),
    (DETAIL, 311, 4.04, 7.65, -13.5, .060),
    (FIT, 417, 11.49, 13.22, -15.5, .060),
    (DETAIL, 476, 22.18, 27.96, -12.8, .060),
    (CLOSE, 660, 11, 488/30, -6.3, .22),
]


def speech(tmp):
    # Time within each line, gain in dB.
    rides = [
        ([0, .72, 1, 3.37, 3.54, 4, 4.43, 4.67, 6.3, 6.44, 6.6, 6.84, 7.3],
         [-.8, -.8, 0, 0, -1.4, -1.4, 0, 1, 1, -1.6, -1.6, .3, 1]),
        ([0, 1.74, 1.9, 2.27, 2.47], [0, 0, -1.5, -1.5, 0]),
        ([0, 2.32, 2.42, 2.65, 2.79], [0, 0, -1.8, -1.8, 0]),
        ([0, .9, .99, 1.1, 1.23], [0, 0, -2.5, -2.5, 0]),
        ([0, 1.23, 1.31, 1.48, 1.62, 3.44, 3.55, 3.9, 4.07, 4.78, 4.88, 4.99, 5.17],
         [0, 0, -3, -3, 0, 0, -1, -1, 0, 0, -1, -1, 0]),
        ([0, 1.24, 1.37, 1.84, 1.98, 3.4, 4.1], [.6, .6, -2, -2, 0, 0, 1.4]),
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
            assert a + len(fit) <= 476*SR//FPS
            clip[a:a+len(fit)] = fit*1.1
        else:
            clip = audio.peak_eq(clip, 2850, 1, 2.2)
        if path == CLOSE:
            # Keep the smile but fade the room in the gaps around the CTA.
            t = np.arange(len(clip))/SR - line[0]/FPS + line[1]
            clip *= np.interp(t, [11, 11.08, 15.93, 16.12], [0, 1, 1, 0])
        voice += clip
    return voice


def music(v):
    chords = [(38,[54,57,61,64]), (35,[54,57,62,66]),
              (40,[55,59,62,66]), (33,[55,59,61,64])]
    curve = ([0, 2.62, 2.90, 5.30, 5.65, 21.80, 22, 26.86, 27, 27.25],
             [.69, .69, .89, .89, 1, 1, .64, .64, .90, 0])
    pulse = 17.37/30
    bed = beat.score(SR, len(v), pulse, 16/30, chords, 11, 37, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 2.62, 2.9, 21.80, 22], [3.6, 3.6, -.5, -.5, .8])


def effects(bed):
    # The material sounds come from the exact shots on screen.
    foley = mono(HAND, "-af", "highpass=f=220,lowpass=f=8400")
    sounds = {281: (33.43, 34.31, .016),
              496: (46.50, 46.89, .077),
              541: (27.21, 27.47, .027)}
    for (frame, path, source, rate), (cut, *_) in zip(SHOTS, SHOTS[1:]):
        if frame not in sounds:
            continue
        start, stop, gain = sounds[frame]
        assert path == HAND and source/FPS <= start < stop <= (source+(cut-frame)*rate)/FPS
        i = round((frame/FPS + (start-source/FPS)/rate)*SR)
        sound = foley[round(start*SR):round(stop*SR)]
        env = np.interp(np.arange(len(sound))/SR, [0, .045, stop-start-.06, stop-start], [0, 1, 1, 0])
        bed[i:i+len(sound)] += (gain*sound*env/abs(sound).max())[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(174, .021), (620, .019)]:
        i = frame*SR//FPS - abs(swish).argmax()
        bed[i:i+len(swish)] += (gain*swish/abs(swish).max())[:, None]


def grade(path):
    if path in (OPEN, CLOSE):
        return "eq=brightness=.012:contrast=1.018:saturation=.95"
    return "eq=brightness=.004:contrast=1.015:saturation=.92"


if __name__ == '__main__':
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as folder:
        tmp = Path(folder)
        v = speech(tmp)
        bed = music(v)
        effects(bed)
        master(tmp, v[:, None]+bed)
        sp.run(['node', HERE/'captions.cjs', tmp, str(END)], check=True)
        caption_y = "if(between(n,88,417)+between(n,472,660),40,1256)"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-trang-hong-B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-trang-hong-A.mp4')
