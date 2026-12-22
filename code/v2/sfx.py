"""Sound effects for every reel. Files in sfx/ were made with earshot (github.com/Leonxlnx/earshot, MIT;
its output is free to use, commercial too, no credit needed).

RULE: 2-5 sound MOMENTS per reel, each tied to something the viewer sees or hears about. Voice always wins.
Literal sounds (siren, engine, helicopter, tyres...) only when the scene is about that thing.

Per line in reels_v2.py:   sfx=[(name, at, gain_db[, max_seconds]), ...]
  name     file in sfx/ without .wav
  at       seconds into the scene, or "w3" = when word 3 is spoken (0-based, "w-1" = last word), "w3+0.2" = 0.2 s later
  gain_db  loudness against the voice (-6 = clearly there, -10 = under the voice)
The PEAK of the sound lands on `at` for short sounds (< 0.6 s); long ones start there.

Reels whose lines have no sfx get the automatic set: hook hit on frame 0, soft whoosh into the turn and
into the last beat, a tick on each badge change (max 2). A reel with its own sfx gets only those + the hook hit.
Set sfx=False on the reel to switch all of this off."""
import os, re
import numpy as np
import soundfile as sf
from math import gcd
from scipy.signal import resample_poly

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")


def _loud(a, sr, win=0.05):
    w = max(1, int(win * sr))
    if len(a) < w: a = np.pad(a, (0, w - len(a)))
    return float(np.sqrt(np.convolve(a ** 2, np.ones(w) / w, "valid").max()) + 1e-9)


def load(name, sr):
    x, r = sf.read(os.path.join(DIR, name + ".wav"), always_2d=True)
    x = x.mean(1)
    if r != sr:
        g = gcd(sr, r); x = resample_poly(x, sr // g, r // g)
    return x.astype(np.float32)


def _when(at, sc):
    if not isinstance(at, str): return sc["s0"] + float(at)
    m = re.fullmatch(r"w(-?\d+)([+-][\d.]+)?", at)
    return sc["words"][int(m[1])][1] + float(m[2] or 0)


def auto(tl):
    cues = []
    if len(tl) > 2: cues.append(("whoosh", tl[len(tl) // 2]["s0"], -9, None))
    if len(tl) > 1: cues.append(("whoosh", tl[-1]["s0"], -9, None))
    ticks = [s["s0"] + c[0] for s in tl for c in s.get("cnt", [])][:2]
    return cues + [("tick", t, -8, None) for t in ticks]


def render(R, tl, n, voice, sr):
    on = np.abs(voice) > 0.02
    ref = float(np.sqrt((voice[on] ** 2).mean())) if on.any() else 0.1
    own = [(c[0], _when(c[1], s), c[2], c[3] if len(c) > 3 else None) for s in tl for c in s.get("sfx", [])]
    cues = [("hook_hit", 0.07, -2, None)] + (own or auto(tl))
    out = np.zeros(n, np.float32); log = []
    for name, t, g, mx in cues:
        a = load(name, sr)
        if mx and len(a) > mx * sr:
            a = a[: int(mx * sr)].copy(); f = int(0.5 * mx * sr); a[-f:] *= np.linspace(1, 0, f) ** 1.5
        a = a * (ref * 10 ** (g / 20) * 1.6 / _loud(a, sr))
        pk = int(np.argmax(np.abs(a))) if len(a) < 0.6 * sr else 0
        i = int(t * sr) - pk
        if i < 0:                       # hit on frame 0: drop the run-up, 3 ms fade in
            a = a[-i:].copy(); i = 0; f = int(0.003 * sr); a[:f] *= np.linspace(0, 1, f)
        a = a[: max(0, n - i)]; out[i:i + len(a)] += a
        log.append(dict(sound=name, at=round(t, 2), gain_db=g, seconds=round(len(a) / sr, 2)))
    return out, log
