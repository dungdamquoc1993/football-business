"""Original instrumental. One quarter note lasts 17.25 frames at 30 fps."""


def score(sr, length):
    from studio.beat import score as instrumental
    chords = [(33,[60,64,67,71]),(29,[57,60,64,67]),(36,[59,62,64,67]),(31,[57,59,62,67])]
    curve = ([0,1.4,1.6,3.8,3.94,13.44,13.7,16.96,17.18,17.58],
             [.75,.75,.92,.92,1,1,.62,.62,1,0])
    return instrumental(sr, length, 17.25/30, 14/30, chords, 7, 23, curve)
