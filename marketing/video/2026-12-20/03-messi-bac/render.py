"""XStars Nemeziz Messi 19 TF, bạc sọc đen. Render both local voice mixes."""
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
OPEN = HERE/'source/01-mat/IMG_3345.MOV'
CLOSE = HERE/'source/01-mat/IMG_3350.MOV'
UPPER = HERE/'source/02-thoai-chung/IMG_3341.MOV'
DETAIL = HERE/'source/02-thoai-chung/IMG_3343.MOV'
HAND = HERE/'source/03-pov/IMG_3374.MOV'
FEET = HERE/'source/04-len-chan/IMG_3385.MOV'
END = 650

# Timeline frame, file, source frame at 30 fps, playback speed.
SHOTS = [
    (0, OPEN, 920, 1),
    (55, HAND, 79, 1),
    (103, FEET, 157, 1),
    (154, HAND, 1022, 1),
    (199, HAND, 553, 1),
    (229, HAND, 341, 1),
    (258, HAND, 402, 1),
    (300, FEET, 890, 1),
    (344, HAND, 1138, 1),
    (399, HAND, 199, 1),
    (443, FEET, 1235, 1),
    (470, FEET, 708, 1),
    (530, CLOSE, 180, 1),
]

# Join the two upper takes in the pause after "mềm". Keep the whole sole take.
LINES = [
    (OPEN, 0, 920/30, 35.64, -4, .046),
    (UPPER, 154, 4.19, 6.69, -13.5, .046),
    (DETAIL, 229, 4.04, 7.65, -13.5, .060),
    (DETAIL, 344, 22.18, 27.96, -13.5, .060),
    (CLOSE, 530, 6, 9.99, -6.2, .075),
]


def speech():
    times = [0, .26, .34, .43, .53, 3.60, 3.67, 3.83, 4.05, 4.2, 4.32,
             6.87, 7.03, 7.40, 7.60, 9.95, 10.05, 10.28, 10.42,
             12.70, 12.78, 12.95, 13.09, 14.91, 15.02, 15.37, 15.54, 16.25, 16.35, 16.46, 16.64]
    gains = [0, 0, -2, -2, 0, 0, -2, -2, -.8, -1.8, 0,
             0, -1.5, -1.5, 0, 0, -1.8, -1.8, 0,
             0, -3, -3, 0, 0, -1, -1, 0, 0, -1, -1, 0]
    voice = np.zeros(END*SR//FPS)
    for path, *line in LINES:
        clip = audio.voice(path, [line], END, times, gains)
        # Match the forward mids on the CTA to the more muted detail takes.
        if path == CLOSE:
            clip = audio.peak_eq(clip, 1270, .82, -3.6)
            clip = audio.peak_eq(clip, 2800, 1.05, -2.6)
        elif path in (UPPER, DETAIL):
            clip = audio.peak_eq(clip, 2850, 1, 2.2)
        voice += clip
    return voice


def music(v):
    chords = [(38,[60,64,65,69]), (34,[57,60,62,65]),
              (29,[57,60,64,67]), (36,[58,62,64,67])]
    curve = ([0, 1.35, 1.6, 3.38, 3.5, 17.44, 17.67, 20.91, 21.12, 21.65],
             [.70, .70, .91, .91, 1, 1, .62, .62, .96, 0])
    pulse = 16.6/30
    bed = beat.score(SR, len(v), pulse, .5, chords, 9, 31, curve)
    return audio.accompany(v, bed, pulse*.75, [0, 1.43, 1.56, 17.44, 17.67], [4, 4, -.6, -.6, 1])


def effects(bed):
    floor = mono(FEET, "-af", "highpass=f=70,lowpass=f=550:p=2,lowpass=f=700:p=2")
    for frame, source, hits in [(103, 157, [5.62, 6.04]), (300, 890, [30.40, 30.76]),
                                (443, 1235, [41.82]), (470, 708, [24.06, 24.48, 25.46])]:
        for peak in hits:
            i = round(((frame-source)/FPS + peak - .05)*SR)
            hit = floor[round((peak-.05)*SR):round((peak+.13)*SR)]
            bed[i:i+len(hit)] += (.06*hit*np.hanning(len(hit))**.65/max(.02, abs(hit).max()))[:, None]
    swish = mono(Path.home()/".local/share/video-workshop/sfx/fit-whoosh.short-bamboo_swish.wav")
    for frame, gain in [(55, .031), (410, .024)]:
        i = frame*SR//FPS - abs(swish).argmax()
        bed[i:i+len(swish)] += (gain*swish/abs(swish).max())[:, None]


def grade(path):
    if path in (OPEN, CLOSE):
        return "eq=brightness=.012:contrast=1.018:saturation=.946"
    return "eq=contrast=1.025:saturation=.865,huesaturation=colors=r+m:saturation=-.55"


if __name__ == '__main__':
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as folder:
        tmp = Path(folder)
        v = speech()
        bed = music(v)
        effects(bed)
        master(tmp, v[:, None]+bed)
        sp.run(['node', HERE/'captions.cjs', tmp, str(END)], check=True)
        caption_y = "if(between(n,104,199)+between(n,259,300)+between(n,345,399),124,1200)"
        picture(tmp, SHOTS, END, grade, caption_y)
        save(tmp/'voice.wav', v)
        lower = mono(tmp/'voice.wav', '-af', 'asetrate=45800,aresample=48000,'
                     'atempo=1.0480349,apad=pad_dur=0.5')[:len(v)]
        audio.export(tmp, tmp/'review.mp4', HERE/'Messi-bac-V2B.mp4', lower[:, None]+bed, END)
        (tmp/'review.mp4').replace(HERE/'Messi-bac-V2A.mp4')
