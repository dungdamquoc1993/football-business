"""Common vertical video and audio export, 30 fps / 48 kHz."""
import json
import subprocess as sp
import wave

import numpy as np

FPS, SR = 30, 48000


def ff(*args):
    sp.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)


def mono(path, *filters):
    raw = sp.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1",
                           "-ar", str(SR), *filters, "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype="<f4")


def save(path, samples):
    with wave.open(str(path), "wb") as w:
        w.setparams((samples.ndim, 2, SR, 0, "NONE", ""))
        w.writeframes((np.clip(samples, -.999, .999) * 32767).astype("<i2").tobytes())


def master(tmp, samples):
    save(tmp/"mix.wav", samples)
    # Two passes, one constant gain for the whole mix.
    norm = "loudnorm=I=-15:TP=-1.6:LRA=8"
    log = sp.run(["ffmpeg", "-i", str(tmp/"mix.wav"), "-af", norm+":print_format=json",
                  "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
    m = json.loads(log[log.rfind("{"):log.rfind("}")+1])
    norm += (f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
             f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    ff("-i", tmp/"mix.wav", "-af", norm, "-ar", SR, tmp/"master.wav")


def picture(tmp, shots, end, grade_for, caption_y):
    inputs, graph = [], []
    for i, (at, path, first, rate) in enumerate(shots):
        count = (shots[i+1][0] if i+1 < len(shots) else end) - at
        inputs.extend(["-ss", first/FPS, "-t", (count*rate+5)/FPS, "-i", path])
        grade = grade_for(path)
        graph.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{rate},fps=30,trim=end_frame={count},"
                     f"scale=1080:1920:flags=lanczos,setsar=1,{grade},format=yuv420p[s{i}]")
    n = len(shots)
    graph.append("".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,settb=1/30,setpts=N[base]")
    graph.append(f"[base][{n}:v]overlay=x=0:y='{caption_y}':shortest=1:format=yuv420,trim=end_frame={end}[v]")
    ff("-filter_complex_threads", 4, *inputs, "-framerate", FPS, "-i", tmp/"sub%04d.png",
       "-i", tmp/"master.wav", "-filter_complex", ";".join(graph),
       "-map", "[v]", "-map", f"{n+1}:a", "-map_metadata", "-1", "-map_chapters", "-1",
       "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-c:a", "aac", "-b:a", "224k", "-movflags", "+faststart", tmp/"review.mp4")
    streams = json.loads(sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of",
                                         "json", tmp/"review.mp4"]))["streams"]
    assert int(streams[0]["nb_frames"]) == end and len(streams) == 2, streams
