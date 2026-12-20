"""Original instrumental. One quarter note lasts 17.25 frames at 30 fps."""
import numpy as np


def score(sr, length):
    rng = np.random.default_rng(50)
    out = np.zeros((length, 2))
    beat = 17.25/30
    def hz(note):
        return 440 * 2**((note-69)/12)
    def put(pos, samples, amp, pan=0):
        start = round((14/30 + beat*pos)*sr)
        n = min(len(samples), length-start)
        if n < 1:
            return
        out[start:start+n] += samples[:n, None]*amp*np.sqrt([1-pan, 1+pan])
    t = np.arange(sr)/sr
    rad = 2*np.pi*t
    sine = np.sin
    exp = np.exp
    noise = rng.normal(size=sr)
    high = np.diff(noise, prepend=0)/1.4
    kick = sine(54*rad + 17*(1-exp(-58*t)))*exp(-14*t) + .15*high*exp(-355*t)
    rim = (.39*noise*exp(-31*t)+.41*sine(196*rad+1.5*(1-exp(-120*t)))*exp(-29*t)
           +.25*sine(483*rad)*exp(-48*t))
    hat = high*exp(-90*t)
    def bass(pos, key, dur):
        p = rad*hz(key)
        x = np.tanh(1.3*sine(p)+.53*sine(2*p)+.28*sine(3*p)+.15*sine(4*p))
        env = (1-exp(-140*t))*exp(-2.65*t)*np.clip((dur*beat-t)/.043,0,1)
        put(pos, x*env, .74)
    def keys(pos, notes, amp):
        for j, note in enumerate(notes):
            p = rad*hz(note)
            x = sine(p+1.38*exp(-14*t)*sine(p*2.002))+.13*sine(3.003*p)
            x *= (1-exp(-550*t))*exp(-8.5*t)
            put(pos+j*.008, x, amp, -.45+j*.21)
            put(pos+.75, x, amp*.18, .45-j*.18)
    # Pickup, then seven short bars. Thin out on the return to camera.
    keys(0, [60,64,67,71], .17)
    keys(.75,[71,76], .10)
    chords = [(33,[60,64,67,71]),(29,[57,60,64,67]),(36,[59,62,64,67]),(31,[57,59,62,67])]
    for i in range(7):
        bar = 2+4*i
        key, notes = chords[i%4]
        for k in range(8):
            if bar+k*.5 >= 23 and k%2 == 0:
                continue
            put(bar+k*.5+rng.uniform(-.009,.009),hat,.078 if k%2==0 else .125, (-1)**k*.32)
        for k in ([0,1.77,2.5] if i%2==0 else [0,1.5,2.77,3.52]):
            if bar+k < 23 or k == 0:
                put(bar+k,kick,1.25 if k==0 else .88)
        for k in [1.02,3.02]:
            put(bar+k, rim, .68 if bar+k < 23 else .43)
        bass(bar, key, .92)
        bass(bar+1.51, key+12, .38)
        bass(bar+2.5, key, .79)
        keys(bar+.51, notes, .175)
        keys(bar+2.76, notes[1:], .135)
        if i in (1,3,4):
            keys(bar+3.51,[notes[-1]+5],.14)
            keys(bar+3.78,[notes[-1]+2],.12)
    keys(29,[60,64,67,71,76],.20)
    bass(29,33,.82)
    env = np.interp(np.arange(length)/sr,
                    [0,1.4,1.6,3.8,3.94,13.44,13.7,16.96,17.18,17.58],
                    [.75,.75,.92,.92,1,1,.62,.62,1,0])
    return out*env[:, None]*(.017/np.sqrt(np.mean(out**2)))
