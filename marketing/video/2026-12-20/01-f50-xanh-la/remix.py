"""Make two level-matched voice mixes over the exact V1 picture."""
import json
import subprocess as sp
import tempfile
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d, maximum_filter1d, uniform_filter1d

from beat import score
from render import END, FACE, FPS, HERE, LINES, SR, WORK, add_effects, ff, master, mono, save

V1 = HERE / "F50-xanh-la-v1.mp4"


def reduce_room(x):
    """Predict late reflections using both mic channels. Keep the left direct signal."""
    n, hop = 1536, 384
    _, _, st = signal.stft(x.T, SR, nperseg=n, noverlap=n-hop)
    z = st.transpose(1, 2, 0).astype('complex128')
    # Weighted prediction error, leaving the first 24 ms untouched.
    hist = np.concatenate([np.pad(z[:, :-i], ((0, 0), (i, 0), (0, 0)))
                           for i in range(3, 11)], axis=2)
    pred = z
    for _ in range(3):
        power = gaussian_filter1d(np.mean(abs(pred)**2, axis=2), 1.2, axis=1)
        weights = 1/(power + 1e-3*power.max(axis=1, keepdims=True) + 1e-11)
        h = hist.conj().transpose(0, 2, 1)*weights[:, None, :]
        cov = h @ hist
        reg = 1e-6 + 1e-3*np.trace(cov, axis1=1, axis2=2) / cov.shape[-1]
        g = np.linalg.solve(cov + reg[:, None, None]*np.eye(cov.shape[-1]), h @ z)
        pred = z - hist @ g
    clean = signal.istft(pred[:, :, 0], SR, nperseg=n, noverlap=n-hop)[1]
    return .82*clean[:len(x)] + .18*x[:, 0]


def dialogue():
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', str(FACE), '-vn', '-ac', '2',
                           '-ar', str(SR), '-f', 'f32le', '-'])
    src = np.frombuffer(raw, dtype='<f4').reshape(-1, 2)
    z = np.zeros(END*SR//FPS)
    for frame, start, stop, db, fade in LINES:
        a, b = round(start*SR), round(stop*SR)
        # Let the filter learn from adjacent audio, then keep just the chosen phrase.
        left = max(0, a-SR)
        line = reduce_room(src[left:b+SR])[a-left:b-left]
        line[:600] *= np.linspace(0, 1, 600)
        n = round(fade*SR)
        line[-n:] *= np.linspace(1, 0, n)**1.4
        at = frame*SR//FPS
        z[at:at+len(line)] = line*10**(db/20)
    return z


def peak_eq(x, freq, q, db):
    a = 10**(db/40)
    w = 2*np.pi*freq/SR
    u, k = np.sin(w)/(2*q), -2*np.cos(w)
    return signal.lfilter([1+u*a, k, 1-u*a], [1+u/a, k, 1-u/a], x)


def voice():
    z = signal.sosfilt(signal.butter(2, 82, 'high', fs=SR, output='sos'), dialogue())
    for freq, q, db in [(168, 1.1, 5.2), (460, 1.3, -4.5), (620, 1.5, -1.1),
                        (1520, 1, -3.1), (3900, .8, 2.7), (10500, .7, 1.5)]:
        z = peak_eq(z, freq, q, db)
    # Ride the quiet end of the hook and the accents in "upper", "ấn tượng" and the CTA.
    times = [0, 2.52, 2.70, 3.56, 3.68, 6.17, 6.27, 6.49, 6.60, 7.60, 7.90, 10.80,
             11, 12.50, 12.58, 12.69, 12.80, 13.50, 13.68, 15.48, 15.54, 15.70, 15.85]
    gains = [0, 0, 2.9, 2.9, 0, 0, -4, -4, 0, 0, 1, 1,
             0, 0, -3.5, -3.5, 0, 0, -.8, -.8, -2, -2, -.8]
    z *= 10**(np.interp(np.arange(len(z))/SR, times, gains)/20)
    power = uniform_filter1d(z**2, round(.023*SR))
    rms = 10*np.log10(np.maximum(1e-12, power))
    level = maximum_filter1d(rms, round(.043*SR), origin=710)
    gain = uniform_filter1d(np.clip((-25-level)*.56, -9, 5), round(.027*SR))
    return .44*np.tanh(z*10**(gain/20)*3.9)


def accompaniment(v):
    bed = score(SR, len(v))
    # Bring out the keys on small speakers and add a dotted eighth stereo echo.
    mids = signal.sosfilt(signal.butter(2, 170, 'high', fs=SR, output='sos'), bed, axis=0)
    bed += .8*mids
    delay = round(.43125*SR)
    bed[delay:] += mids[:-delay, ::-1]*.26
    # Ease the music up between phrases, using the same curve for both versions.
    rms = uniform_filter1d(v**2, 4800)
    active = uniform_filter1d(np.clip((10*np.log10(np.maximum(rms, 1e-10))+43)/16, 0, 1), 8000)
    gain = np.interp(np.arange(len(v))/SR, [0, 1.55, 1.6, 13.4, 13.7], [4, 4, -.6, -.6, 1])
    bed *= 10**((gain+2.4*(1-active))/20)[:, None]
    add_effects(bed)
    return bed


def export(tmp, name, mix):
    master(tmp, mix)
    out = tmp / name
    ff('-i', V1, '-i', tmp/'master.wav', '-map', '0:v:0', '-map', '1:a:0',
       '-map_metadata', '-1', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '224k',
       '-movflags', '+faststart', out)
    streams = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams',
                                         '-of', 'json', out]))['streams']
    assert len(streams) == 2 and int(streams[0]['nb_frames']) == END
    assert all(abs(float(s['duration'])-END/FPS) < .001 for s in streams)
    out.replace(HERE/name)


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
