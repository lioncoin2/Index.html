"""sound.py FILM.mp4 CUES.json OUT.mp4 : our own music bed + effects, mixed to -14.1 LUFS, put under the film.
The bed and the built-in effects are synthesised here from sine waves and noise. Real recordings come from sounds/ (tools/find_sound.py files them with their licence):
["real:NAME", second, gain, {"d": seconds to keep after the hit, "rate": 1.1 = higher and shorter, "lo": 100, "hi": 6000, "at": "start"}]. The HIT of the recording lands on the second, not its beginning.
"cast": true lets real recordings play the built-in effects (sounds/CAST.json says which), so an old cue list sounds real without being rewritten.
CUES: {"dur": 24, "dip": [21, 22], "cues": [["snip", 1.18, 0.8], ["water", 0, 0.5, {"d": 24}], ...]}  [name, second, gain, options]
Needs only numpy and ffmpeg."""
import json, subprocess, sys, tempfile, os
import numpy as np
SR = 44100
rs = np.random.RandomState(7)


def tt(d): return np.arange(int(d * SR)) / SR
def noise(d): return rs.randn(int(d * SR)).astype(np.float64)
def band(x, lo, hi, soft=.25):
    """band-pass with soft edges (in the frequency domain)"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-6
    p = 1 / soft; g = 1 / (1 + np.exp(np.clip(p * np.log(lo / f), -300, 300))) / (1 + np.exp(np.clip(p * np.log(f / hi), -300, 300)))
    return np.fft.irfft(X * g, len(x))
def env(d, a, r, p=2):
    t = tt(d); return np.minimum(t / max(a, 1e-4), 1) * np.clip((d - t) / max(r, 1e-4), 0, 1) ** p
def norm(x): return x / (np.abs(x).max() + 1e-9)
def sweep(f0, f1, d, p=1.): t = tt(d); f = f0 * (f1 / f0) ** ((t / d) ** p); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def add(a, b, at):
    i = int(at * SR); j = 0
    if i < 0: j = -i; i = 0
    n = min(len(b) - j, len(a) - i)
    if n > 0: a[i:i + n] += b[j:j + n]
def grains(d, rate, one, seed=1, dens=lambda u: 1.):
    """many small random sounds: rate per second, one(r) returns a grain"""
    r = np.random.RandomState(seed); x = np.zeros(int(d * SR) + SR)
    for _ in range(int(rate * d)):
        u = r.rand()
        if r.rand() < dens(u): add(x, one(r) * (.4 + .6 * r.rand()), u * d)
    return x[:int(d * SR)]
def soft(x, a): return x * np.sin(np.minimum(np.arange(len(x)) / SR / a, 1) * np.pi / 2) ** 2
def click(f, d): t = tt(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * 5 / d)


# ---------- effects: each returns one mono array with a peak of 1
def snip(**o):  # scissors: two metal edges, then the close
    x = np.zeros(int(.3 * SR)); add(x, band(noise(.09), 2500, 9000) * env(.09, .03, .06), 0)
    add(x, sum(click(f, .12) for f in (3150, 4720, 7010)) * .4, .085); add(x, band(noise(.03), 1500, 9000) * env(.03, .001, .03) * 1.5, .085); return norm(x)
def pluck(**o):  # a hair leaving the skin: stretch, then a soft pop
    x = np.zeros(int(.7 * SR)); add(x, band(sweep(180, 420, .35) + .5 * noise(.35), 150, 1600) * env(.35, .3, .04) * .35, 0); add(x, sweep(620, 130, .11) * env(.11, .002, .1), .35); add(x, band(noise(.05), 800, 5000) * env(.05, .001, .05) * .5, .35); return norm(x)
def glide(f0=260, f1=900, d=.3, **o): return norm(sweep(f0, f1, d) * env(d, d * .5, d * .35))  # a rising note: something lifts off
def pop(f=500, **o): x = sweep(f, f * 2.1, .07) * env(.07, .003, .06); return norm(x)
def plop(**o): x = sweep(380, 90, .16, .6) * env(.16, .002, .15); return norm(x)
def whoosh(d=.6, lo=160, hi=1500, **o):
    n = noise(d); t = tt(d) / d; b = band(n, lo, hi * .4) * (1 - t) + band(n, lo * 2, hi) * t; return norm(b * np.sin(np.pi * t) ** 2)
def thud(**o): x = sweep(120, 42, .4, .5) * env(.4, .003, .39) + band(noise(.4), 60, 500) * env(.4, .002, .1) * .3; return norm(x)
def boom(**o): x = sweep(75, 34, 1.4, .6) * env(1.4, .006, 1.39) + .25 * band(noise(1.4), 40, 220) * env(1.4, .01, 1.); return norm(x)
def breath(d=1.3, **o): return norm(band(noise(d), 480, 1700) * np.sin(np.pi * tt(d) / d) ** 2)  # someone asleep
def riser(d=1.5, **o): t = tt(d) / d; return norm(band(noise(d), 200, 2600) * t ** 2.5 * np.clip((1 - t) * 30, 0, 1) + .35 * sweep(90, 300, d) * t ** 2 * np.clip((1 - t) * 30, 0, 1))
def squish(d=.5, seed=2, **o): return norm(band(grains(d, 70, lambda r: sweep(160 + 300 * r.rand(), 90 + 700 * r.rand(), .05) * env(.05, .008, .04), seed) + .35 * noise(d) * env(d, .05, d * .8), 120, 2400) * env(d, .04, d * .5))
def scrape(d=.8, f=1800, rate=23, grain=0, **o):
    t = tt(d)
    if grain: return norm(.5 * band(noise(d), .6 * f, 1.5 * f) * (.25 + .75 * np.abs(np.sin(2 * np.pi * rate * t + 2 * np.sin(5 * t))) ** 3) * env(d, .06, .2) + grains(d, 60 * grain, lambda r: click(700 + 1500 * r.rand(), .011), 5) * env(d, .05, .2))  # many small catches of the nail, little hiss
    return norm(band(noise(d), .6 * f, 1.6 * f) * (.55 + .45 * np.abs(np.sin(2 * np.pi * rate * t + 2 * np.sin(5 * t)))) * env(d, .1, .2) + .4 * grains(d, 70, lambda r: click(900 + 1700 * r.rand(), .014), 5))
def crackle(d=2., rate=40, seed=3, **o): return norm(grains(d, rate, lambda r: band(noise(.03), 1200, 9000) * env(.03, .001, .025), seed) * env(d, .2, .4))
def germs(d=4., rate=9, seed=4, **o): return norm(grains(d, rate, lambda r: sweep(300 + 500 * r.rand(), 700 + 900 * r.rand(), .08) * env(.08, .03, .05), seed, lambda u: .25 + .75 * u))
def cells(d=3., rate=9, seed=6, **o): return norm(grains(d, rate, lambda r: sweep(240 + 120 * r.rand(), 90, .2, .6) * env(.2, .08, .12), seed))
def sizzle(d=3., **o): return norm(band(noise(d), 3000, 10000) * .3 * env(d, .4, .8) + grains(d, 60, lambda r: band(noise(.02), 2500, 9000) * env(.02, .001, .018), 9) * env(d, .4, .8))
def water(d=5., fade=.15, **o):
    x = band(noise(d), 500, 4200) * .3 + band(noise(d), 120, 500) * .5 + o.get('drops', .1) * grains(d, 170, lambda r: sweep(700 + 1500 * r.rand(), 1600 + 2400 * r.rand(), .018) * env(.018, .002, .015), 8); return norm(x * env(d, fade, fade, 1))
def drip(**o): return norm(sweep(620, 1700, .06, .5) * env(.06, .002, .055))
def chime(notes=(880, 1318.5, 1760), **o):
    x = np.zeros(int(1.6 * SR))
    for i, f in enumerate(notes): add(x, sum(a * click(f * k, 1.2) for k, a in ((1, 1), (2.0, .35), (3.01, .15))), i * .09)
    return norm(x * env(1.6, .002, .8))
def shimmer(d=4., seed=5, **o): return norm(grains(d, 9, lambda r: click(float(r.choice([1174.7, 1396.9, 1760, 2093, 2349.3, 2793.8])), .5), seed) * env(d, .5, 1.) + .12 * band(noise(d), 5000, 11000) * env(d, 1., 1.))
def heart(**o): x = np.zeros(int(.7 * SR)); add(x, sweep(95, 42, .2) * env(.2, .035, .16), 0); add(x, .5 * sweep(85, 40, .2) * env(.2, .035, .16), .2); return norm(x)
def beat(**o):  # the drum of the tense part: sudden, low, short, and a second, softer hit .2 s later (measured on four references: 1, .37 between the hits, .6)
    t = tt(.5); one = lambda a, r=.012, z=.3: (np.sin(2 * np.pi * np.cumsum(46 + 104 * np.exp(-np.clip(t - a, 0, 9) * 28)) / SR) * np.clip((t - a) / r, 0, 1) * np.clip((a + .2 - t) / .07, 0, 1) + z * band(noise(.5), 90, 450) * np.clip((t - a) / .002, 0, 1) * np.exp(-np.clip(t - a, 0, 9) * 45))
    return norm(np.tanh(1.6 * one(0)) + .5 * np.tanh(1.6 * one(.16, .1, 0)))
def buzz(d=1., f=110, **o):
    t = tt(d)
    if f > 300: ph = np.cumsum(f * (1 + .045 * np.sin(2 * np.pi * 1.6 * t) + .02 * np.sin(2 * np.pi * 5.3 * t + 1) + .008 * np.interp(t, np.linspace(0, d, 24), np.random.RandomState(4).randn(24)))) / SR; return norm(band(np.sign(np.sin(2 * np.pi * ph)), 300, 4600) * (.6 + .4 * np.sin(2 * np.pi * 1.1 * t + .6)) * (1 + .25 * np.sin(2 * np.pi * 13 * t)) * env(d, .1, .2))  # a flying insect: never one steady tone
    return norm(band(np.sign(np.sin(2 * np.pi * f * t)) * (1 + .4 * np.sin(2 * np.pi * 13 * t)), 80, 1400 if f < 300 else 5200) * env(d, .1, .2))
def motor(d=1.2, up=True, **o):
    t = tt(d); f = np.interp(t / d, [0, .3, 1], [38, 52, 66 if up else 44]); p = np.cumsum(f) / SR; x = np.sin(2 * np.pi * p) + .7 * np.sign(np.sin(2 * np.pi * p * 2)) * .5 + band(noise(d), 200, 1800) * .5 * (.5 + .5 * np.sin(2 * np.pi * p)); return norm(x * env(d, .12, .5))
def flutter(d=1., rate=16, g=.07, **o): return norm(grains(d, rate, lambda r: band(noise(g), 700, 6000) * env(g, g * .28, g * .7), 12) * env(d, .05, .2))
def tick(**o): return norm(click(1900, .025) + .5 * band(noise(.025), 1500, 7000) * env(.025, .001, .02))
def cash(**o): x = np.zeros(int(1.1 * SR)); add(x, band(noise(.06), 1500, 8000) * env(.06, .001, .05), 0); add(x, chime((2093, 2637)), .07); return norm(x)
def fail(**o): x = np.zeros(int(1.1 * SR)); [add(x, buzz(.34, f) * .8, i * .3) for i, f in enumerate((196, 155.6))]; return norm(x)
def smack(**o): return norm(band(noise(.12), 300, 3500) * env(.12, .001, .11) + .6 * sweep(260, 90, .12) * env(.12, .001, .11))
def cough(f=165, **o):  # a cough: the burst of air, then a short pressed voice; two formants make it a throat
    d = .42; t = tt(d); air = band(noise(d), 450, 3800) * env(d, .004, .16, 1.5); p = np.cumsum(np.interp(t, [0, .06, d], [f * 1.5, f * 1.15, f * .7])) / SR; v = sum(np.sin(2 * np.pi * p * k) / k ** .7 for k in range(1, 14)) + .5 * noise(d); v = band(v, 380, 1000) + .7 * band(v, 1100, 2100); return norm(.9 * norm(air) + .75 * norm(v * np.clip((t - .035) / .02, 0, 1) * env(d, .001, .33)))
def gasp(d=.5, **o): t = tt(d) / d; return norm((band(noise(d), 700, 2600) * (.4 + .6 * t) + .7 * band(noise(d), 2600, 5200) * t) * np.sin(np.pi * t ** 1.5) ** 1.2)  # air drawn in with a start
def slosh(d=.9, **o): return norm(band(noise(d), 260, 1500) * np.sin(np.pi * tt(d) / d) ** 2 * (.55 + .45 * np.sin(2 * np.pi * 5.5 * tt(d))) + .8 * band(grains(d, 38, lambda r: sweep(260 + 500 * r.rand(), 600 + 1100 * r.rand(), .07) * env(.07, .01, .055), 9)[:int(d * SR)], 200, 3000))  # liquid thrown from side to side
def yawn(**o): t = tt(1.3); f = np.interp(t, [0, .35, 1.3], [170, 235, 105]); p = np.cumsum(f) / SR; return norm(band(sum(np.sin(2 * np.pi * p * k) / k for k in range(1, 9)) + .3 * noise(1.3), 150, 1100) * env(1.3, .2, .8))
def crickets(d=6., **o): t = tt(d); return norm(np.sin(2 * np.pi * 4300 * t) * np.clip(np.sin(2 * np.pi * 26 * t), 0, 1) * (np.sin(2 * np.pi * 1.4 * t) > .35) * env(d, .5, .8, 1))
FX = {k: v for k, v in globals().items() if callable(v) and k in 'snip pluck glide pop plop whoosh thud boom riser squish breath scrape crackle germs cells sizzle water drip chime shimmer heart beat buzz motor flutter tick cash fail smack yawn crickets cough gasp slosh'.split()}

LIB = os.environ.get('SOUND_LIB') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sounds')
def real(name, d=None, rate=1., lo=0, hi=0, at='hit', **o):
    """a filed recording -> (sound with a peak of 1, seconds from its beginning to its hit)"""
    C = json.load(open(os.path.join(LIB, 'CREDITS.json')))
    if name not in C: raise SystemExit(f'real:{name} is not in sounds/CREDITS.json: tools/find_sound.py search, then keep')
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(LIB, name + '.ogg'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float); h = C[name]['hit'] / rate
    if rate != 1: x = np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)
    if lo or hi: x = band(x, lo or 20, hi or 18000, .15)
    if d: x = x[:int((h + d) * SR)].copy(); n = min(len(x), int(min(.12, d * .4) * SR)); x[-n:] *= np.linspace(1, 0, n) ** 1.5
    return norm(x), (0. if at == 'start' else h)

def ear(x):  # A-weighting: how loud the ear takes it; without it a wet click matched to a dull thump came out 15 dB too sharp
    f = np.fft.rfftfreq(len(x), 1 / SR) ** 2; return np.fft.irfft(np.fft.rfft(x) * 1.2589 * 12194 ** 2 * f ** 2 / ((f + 20.6 ** 2) * np.sqrt((f + 107.7 ** 2) * (f + 737.9 ** 2)) * (f + 12194 ** 2)), len(x))
def cast(name, k, o, plan):
    """"cast": true in the cues: the built-in effect is played by a real recording from sounds/CAST.json, as loud as ours was, its hit on the second of the cue (loudest: a passing sound, its loudest moment where ours had it). The takes change from cue to cue, so none repeats next to itself.
    under: how much of our own sound stays below it (for the low body that small recordings lack)"""
    top = lambda x: (lambda c: np.sqrt(np.maximum(c[4410:] - c[:-4410], 0) / 4410)[:len(x)])(np.cumsum(np.pad(ear(x) ** 2, (2206, 2205)))); own = FX[name](**o) if name in HARD else soft(FX[name](**o), SOFT.get(name, .02)); e = top(own); p = plan[name]; m = .01 if name in HARD else e.argmax() / SR if p.get('loudest') else .05
    x, h = real(p['use'][k % len(p['use'])], d=o.get('d') or (None if p.get('at') == 'start' else len(own) / SR + .35), at=p.get('at', 'hit'), rate=1 + .03 * ((k * 2) % 5 - 2), lo=p.get('lo', 0), hi=min(o.get('hi', 9000) * 2, p.get('hi', 18000)))
    pos = 0. if p.get('at') == 'start' else m - h; a = np.zeros(int((max(len(x) / SR + max(pos, 0), len(own) / SR + max(-pos, 0)) + .01) * SR)); u = p.get('under', 0.); off = max(-pos, 0)
    add(a, x * e.max() / (top(x).max() + 1e-9) * (1 - u * .5), max(pos, 0)); u and add(a, own * u, off); return a, off


HARD = {'beat', 'thud', 'cough'}  # only these may strike; everything else swells in, as in the references (a cough is a strike by nature)
SOFT = {'boom': .28, 'heart': .05, 'snip': .03, 'smack': .03, 'cash': .03, 'plop': .12, 'pop': .06, 'drip': .05}  # seconds of swelling; .02 for the rest


# ---------- the bed: 75 beats a minute = one beat every 0.8 s, 30 beats = 24.0 s, so it loops without a seam (measured: all references use this grid)
def bed(dur=24., bpm=75, key=0, tune=1., pulse=1., beat=.003):  # beat: detuning of the pad (.003 throbs audibly, .0006 stands still); tune: how loud the plucked figure is (0 = only held notes); pulse: the bass and the soft drum
    n = int(dur * SR); x = np.zeros(n * 2); b = 60 / bpm; k = 2 ** (key / 12)
    m, M = (0, 3, 7), (0, 4, 7); chords = [(55.0, m), (65.41, M), (43.65, M), (41.2, M), (55.0, m), (73.42, m), (43.65, M), (73.42, m), (41.2, M), (41.2, (0, 4, 10))]  # a new chord every bar
    bars = int(round(dur / (3 * b)))
    for i in range(bars):
        root, tri = chords[i % 10]; root *= k; t0 = i * 3 * b; d = 3 * b
        t = tt(d + .5); e = np.sin(np.minimum(t / .5, 1) * np.pi / 2) * np.sin(np.clip((d + .5 - t) / .5, 0, 1) * np.pi / 2)
        pad = sum(np.sin(2 * np.pi * root * 4 * 2 ** (s / 12) * (1 + dt) * t + s) for s in tri for dt in (-beat, beat)) * .05
        add(x, (pad + .19 * np.sin(2 * np.pi * root * 2 * t) * (1 + .25 * min(tune + pulse, 1) * np.sin(2 * np.pi * .8 * t))) * e, t0)
        for j in range(6):  # half-beat bass pulse
            u = tt(.42); f = root * 2 * (2 if j in (3, 5) else 1)
            p = np.tanh(1.8 * np.sin(2 * np.pi * f * u) + .5 * np.sin(2 * np.pi * f * 2 * u)) * np.exp(-u * 3.6) * np.sin(np.minimum(u / .16, 1) * np.pi / 2) ** 2 * np.clip((.42 - u) / .16, 0, 1)
            add(x, pulse * p * (.42 if j % 2 == 0 else .27), t0 + j * b / 2)
        for j in range(3): add(x, soft(thud(), .05)[:int(.3 * SR)] * pulse * (.2 if j == 0 else .1), t0 + j * b)
        for j in range(6):  # soft pizzicato figure
            s = (tri[0], tri[2], tri[1] + 12, tri[2], 12, tri[2], tri[1] + 12)[j]; u = tt(.4); f = root * 8 * 2 ** (s / 12)
            while f > 700: f /= 2
            add(x, (np.sin(2 * np.pi * f * u) + .4 * np.sin(4 * np.pi * f * u)) * np.exp(-u * 9) * np.minimum(u / .015, 1) * tune * (.1 if (j + i) % 3 else .15), t0 + j * b / 2)
            if j % 2: add(x, band(noise(.04), 5000, 11000) * env(.04, .001, .035) * .035 * tune, t0 + j * b / 2)
    x[:n] += x[n:2 * n]; return x[:n]


CHORDS = [(55.0, (0, 3, 7)), (65.41, (0, 4, 7)), (43.65, (0, 4, 7)), (41.2, (0, 4, 7)), (55.0, (0, 3, 7)), (73.42, (0, 3, 7)), (43.65, (0, 4, 7)), (73.42, (0, 3, 7)), (41.2, (0, 4, 7)), (41.2, (0, 4, 10))]  # the same as in bed()
def fill(y, F, key=0, dur=24.):  # F: from holes.py, how loud three or four layers are at least, dB against the whole film, every half second. Where the film is weaker, a soft held chord of the bed comes up
    n = len(y); f = np.fft.rfftfreq(n, 1 / SR); X = np.fft.rfft(y); t = tt(dur)[:n]; k = 2 ** (key / 12); rms = np.sqrt((y ** 2).mean()); h = n // 48; T = (np.arange(-1, 49) + .5) * .5
    for (lo, hi), G in zip(((30, 100), (300, 1000), (1000, 2400)), F):
        now = np.sqrt((np.fft.irfft(X * ((f >= lo) & (f < hi)), n)[:h * 48].reshape(48, h) ** 2).mean(1)); want = rms * 10 ** (np.array(G) / 20); a = np.sqrt(np.maximum(want ** 2 - now ** 2, 0)) * (now < want * .8); a = np.interp(t, T, np.concatenate([a[-1:], a, a[:1]])); v = np.zeros(n)
        for i, (r, tri) in enumerate(CHORDS):
            w = sum(np.clip((t + s - i * 2.4) / .3 + .5, 0, 1) * np.clip(((i + 1) * 2.4 - t - s) / .3 + .5, 0, 1) for s in ((0, dur) if i == 0 else (-dur, 0) if i == 9 else (0,))); s0 = np.nonzero(w > 0)[0]
            if not len(s0): continue
            notes = [min((r * k * m for m in (1, 1.5, 2)), key=lambda q: abs(q - 80))] if lo == 30 else [q for q in (r * k * 2 ** (s / 12 + o) for s in tri for o in range(7)) if lo * 1.1 < q < min(hi * .8, 1700)][:5]
            v[s0] += w[s0] * sum(np.sin(2 * np.pi * q * (1 + d) * t[s0] + j * 2.1) * (1 if lo == 30 else 1 + .3 * np.sin(2 * np.pi * (.4 + .13 * j) * t[s0] + j)) for j, q in enumerate(notes) for d in ((0,) if lo == 30 else (-.0012, .0012))) / np.sqrt(max(1, len(notes)) * (1 if lo == 30 else 2) / 2)
        y = y + a * v
    if len(F) > 3:  # the fourth layer, 2.4 to 6 kHz: small regular bells (4.5 a second, notes of the chord that is sounding), only as loud as they have to be
        lo, hi = 2400, 6000; now = np.sqrt((np.fft.irfft(np.fft.rfft(y) * ((f >= lo) & (f < hi)), n)[:h * 48].reshape(48, h) ** 2).mean(1)); want = rms * 10 ** (np.array(F[3]) / 20); a = np.sqrt(np.maximum(want ** 2 - now ** 2, 0)) * (now < want * .7); a = np.interp(t, T, np.concatenate([a[-1:], a, a[:1]])); v = np.zeros(2 * n); r0 = np.random.RandomState(12)
        for j in range(int(dur * 4.5)):
            r, tri = CHORDS[int(j / 4.5 / 2.4) % 10]; q = [z for z in (r * k * 2 ** (s / 12 + o) for s in tri for o in range(4, 8)) if 2450 < z < 4600]
            if q: u = tt(.5); add(v, np.sin(2 * np.pi * q[r0.randint(len(q))] * u) * np.exp(-u * 11) * np.minimum(u / .006, 1) * (.8 + .4 * r0.rand()), j / 4.5)
        v[:n] += v[n:]; v = v[:n]; y = y + a * v / np.sqrt((v ** 2).mean())
    return y


def lufs(p):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = e[e.rindex('Summary'):]; return float(s.split('I:')[1].split()[0]), float(s.split('Peak:')[1].split()[0])


def shape(x):  # tone balance measured on the references: more at 120-250 Hz, less at 250-500 Hz
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-6; o = lambda c, w: np.exp(-(np.log2(f / c) / w) ** 2)
    return np.fft.irfft(X * 10 ** ((4.5 * o(180, .5) - 7 * o(350, .5)) / 20), len(x))
def tone(x, eq):  # eq: {octave centre in Hz: dB}; above 9 kHz the family is silent
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1; c = sorted((float(k), v) for k, v in eq.items()) or [(1000., 0.)]
    g = np.interp(np.log2(f), [np.log2(k) for k, _ in c], [v for _, v in c]); return np.fft.irfft(X * 10 ** (g / 20) / np.sqrt(1 + (f / 7600) ** 26), len(x))
def wide(x, db=-3.):  # stereo: a short smeared copy, opposite in the two ears; it disappears in mono, bass stays in the centre
    r = np.random.RandomState(4); k = r.randn(int(.028 * SR)) * np.exp(-np.arange(int(.028 * SR)) / (.009 * SR)); n = len(x)
    S = np.fft.rfft(x) * np.fft.rfft(k, n); f = np.fft.rfftfreq(n, 1 / SR) + 1; s = np.fft.irfft(S / np.sqrt(1 + (110 / f) ** 4), n)
    s *= np.sqrt((x ** 2).mean() / (s ** 2).mean()) * 10 ** (db / 20); return np.stack([x + s, x - s], 1)
def hit(x):  # the first moment of every effect stands out more
    k = lambda n: np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same')) + 1e-5
    return x * np.clip(k(600) / k(9000), .85, 1.15)


def tiles(y, G):  # G: dB per second and octave (45 Hz to 11 kHz), from tiles.py; the nine bands add up to exactly the whole
    X = np.fft.rfft(y); f = np.log2(np.fft.rfftfreq(len(y), 1 / SR) + 1); c = np.log2([45, 90, 180, 355, 710, 1400, 2800, 5600, 11200]); t = tt(len(y) / SR)[:len(y)]; o = np.zeros(len(y)); T = np.arange(-1, len(G) + 1) + .5
    for j in range(9):
        w = np.interp(f, np.stack([c - .4, c + .4], 1).ravel(), np.repeat(np.eye(9)[j], 2)); g = np.concatenate([G[-1:, j], G[:, j], G[:1, j]]); o += np.fft.irfft(X * w, len(y)) * 10 ** (np.interp(t, T, g) / 20)
    return o


def split(y):  # four layers that add up to the whole: bass, low middle, high middle, treble (borders 150, 600, 2400 Hz)
    X = np.fft.rfft(y); f = np.log2(np.fft.rfftfreq(len(y), 1 / SR) + 1); e = np.log2([150, 600, 2400]); up = [np.clip((f - q) / .3 + .5, 0, 1) for q in e]
    return [np.fft.irfft(X * w, len(y)) for w in (1 - up[0], up[0] * (1 - up[1]), up[1] * (1 - up[2]), up[2])]


def limit(y, top=.80):  # true peak (4 x oversampled) stays under `top`; the gain goes down 2.5 ms before the peak and comes back softly
    n = len(y); p = np.max([np.abs(np.fft.irfft(np.fft.rfft(y[:, k]), n * 4) * 4).reshape(-1, 4).max(1) for k in range(y.shape[1])], 0); w = 110
    g = np.minimum(1, top / np.maximum(p, 1e-9)); g = np.lib.stride_tricks.sliding_window_view(np.pad(g, w, mode='wrap'), 2 * w + 1).min(1); g = np.convolve(np.pad(g, w, mode='wrap'), np.ones(2 * w + 1) / (2 * w + 1), 'valid'); return y * g[:, None]


def build(c):
    dur = c.get('dur', 24); n = int(dur * SR); t = tt(dur); g = np.ones(n)
    a, z = c.get('dip', [dur - 3.6, dur - 2]); g = 1 - c.get('hush', .55) * np.clip((t - a) / .25, 0, 1) * np.clip((z + .1 - t) / .2, 0, 1)  # hush before the loop
    fx = np.zeros(n * 2)
    B = c.get('beats')  # [first, last, gain]: a drum every 0.8 s from exactly `first`, growing towards the last; one more opens the film
    k = int(round((B[1] - B[0]) / .8)) if B else -1
    hits = ([['beat', .025, c.get('open', .5)]] if c.get('open', .5) else []) + [['beat', round(B[0] + .005 + i * .8, 3), B[2] * (.75 + .25 * i / max(k, 1))] for i in range(k + 1)]
    plan = json.load(open(os.path.join(LIB, 'CAST.json'))) if c.get('cast') else {}; turn = {}
    if isinstance(c.get('cast'), dict): plan = {**plan, **c['cast']}  # {"cough": {"use": [...]}} changes one part for this film, {"pop": null} gives it back to our own sound
    for q in c['cues'] + hits:
        name, at, vol, o = q[0], q[1], q[2], (q[3] if len(q) > 3 else {})
        if name.startswith('real:'): x, h = real(name[5:], **o); add(fx, x * vol, at - h if at >= h else at - h + dur); continue  # what begins before second 0 is heard at the end of the loop
        if plan.get(name): k = turn[name] = turn.get(name, -1) + 1; x, h = cast(name, k, o, plan); add(fx, x * vol, at - h if at >= h else at - h + dur); continue
        add(fx, (band(FX[name](**o), 30, 200 if c['dark'] is True else c['dark'], .1) if name == 'beat' and c.get('dark') else FX[name](**o) if name in HARD else soft(FX[name](**o), max(SOFT.get(name, .02), c.get('swell', 0)))) * vol * {'cells': .55, 'heart': .75}.get(name, 1), at)
    fx[:n] += fx[n:2 * n]; fx = band(fx[:n], 55, 16000, .15) * (.45 + .55 * (g - g.min()) / (1 - g.min() + 1e-9))  # tails wrap to the start: the loop has no seam
    e = np.sqrt(np.convolve(fx ** 2, np.ones(4410) / 4410, 'same')); duck = 1 - c.get('duck', .4) * np.clip(e / .2, 0, 1)
    lv = c.get('level', []); q = 10 ** (np.interp(t, [p[0] for p in lv], [p[1] for p in lv]) / 20) if lv else 1.; fx = fx * q; g = g * q  # level: [[second, dB], ...] from tone of the reference
    b = bed(dur, c.get('bpm', 75), c.get('key', 0), c.get('tune', 1.), c.get('pulse', .5), c.get('beat', .003)); y = tone(shape(b / np.sqrt((b ** 2).mean()) * .15 * c.get('bed', 1) * g * duck + hit(fx) * 1.3 * c.get('fx', 1)), c.get('eq', {}))
    for a, z, lo, hi, db in c.get('bands', []): y = y + np.clip((t - a) / .4 + .5, 0, 1) * np.clip((z - t) / .4 + .5, 0, 1) * (10 ** (db / 20) - 1) * band(y, lo, hi, .12)  # [from, to, low Hz, high Hz, dB]
    if 'tiles' in c: y = tiles(y, np.array(c['tiles']))
    # no sub-bass outside the tense part: under 80 Hz all seven references are silent (-55 dB) before second 6 and after second 18; it comes in with the danger
    on = np.zeros(n)
    for a1, z1 in c.get('sub', [[6, 18]]): on = np.maximum(on, np.clip((t - a1) / .5 + .5, 0, 1) * np.clip((z1 - t) / .5 + .5, 0, 1))
    X = np.fft.rfft(y); f = np.fft.rfftfreq(n, 1 / SR) + 1e-6; low = np.fft.irfft(X / (1 + (f / 97) ** 30), n); y = y - low * (1 - on)
    for a1, z1, hz, v, *hz2 in c.get('hold', []):  # one held low note [from, to, Hz, loudness against the whole film, end Hz if it glides]: the references keep one note under the quiet half and across the loop
        for w in ((0, dur) if z1 > dur else (0,)): y = y + v * 2 ** .5 * np.sqrt((y ** 2).mean()) * np.sin(2 * np.pi * np.cumsum(hz * ((hz2[0] if hz2 else hz) / hz) ** np.clip((t + w - a1) / (z1 - a1), 0, 1)) / SR) * np.clip((t + w - a1) / .12, 0, 1) * np.clip((z1 - t - w) / .25, 0, 1)
    for a1, z1, lo, hi, db, *k in c.get('last', []):
        if k == ['low']: continue  # done after the limiter
        y = y + np.clip((t - a1) / .16 + .5, 0, 1) * np.clip((z1 - t) / .16 + .5, 0, 1) * (10 ** (db / 20) - 1) * band(y, lo, hi, .12)  # like bands, after the tiles
    k = c.get('even', .45)  # quiet moments come up, loud ones go down a little: the references breathe over 8 to 10 dB only
    s = np.cumsum(np.concatenate([[0], y[-4410:], y, y[:4410]]) ** 2); e = np.sqrt((s[8820:8820 + n] - s[:n]) / 8820) + 1e-4; q = (e / np.median(e)) ** -k; y = y * np.clip(q, .5, 2) * np.where((t > a) & (t < z), np.minimum(1, 1 / q), 1)
    rd = c.get('ride')  # one dB value per second, from tiles.py: the last hand on the fader, so loud and quiet seconds lie where they do in the reference
    if rd: y = y * 10 ** (np.interp(t, np.arange(len(rd)) + .5, rd) / 20)
    if 'fine' in c:  # step: .075 = stairs, .001 = one smooth line. From fine.py: dB for four layers in every fifth of a second, so that swells and stops happen when they do in the reference
        F = np.array(c['fine']); T = ((np.arange(-1, len(F) + 1) + .5) * .2)[:, None] + np.array([-c.get('step', .075), c.get('step', .075)]); T = T.ravel(); y = sum(p * 10 ** (np.interp(t, T, np.repeat(np.concatenate([F[-1:, j], F[:, j], F[:1, j]]), 2)) / 20) for j, p in enumerate(split(y)))
    for a1, z1, lo, hi, k in c.get('steady', []):  # [from, to, low Hz, high Hz, 0..1]: this layer holds its level while the drum strikes (references: .7 to 1 dB from one tenth of a second to the next at 100 to 300 Hz)
        p = band(y, lo, hi, .08); mean = lambda w: np.sqrt(np.convolve(np.pad(p ** 2, w // 2, mode='wrap'), np.ones(w) / w, 'same')[w // 2:w // 2 + n]) + 1e-5
        y = y + p * (np.clip((mean(int(2.4 * SR)) / mean(int(.12 * SR))) ** k, .3, 3) - 1) * np.clip((t - a1) / .3 + .5, 0, 1) * np.clip((z1 - t) / .3 + .5, 0, 1)
    if 'fill' in c: y = fill(y, c['fill'], c.get('key', 0), dur)
    for a1, z1, lo, hi, db in c.get('still', []):  # the breath before the hit: this layer goes away for a moment (references: -42 dB before the turning point, -18 after it)
        y = y + np.clip((t - a1) / .2, 0, 1) * np.clip((z1 - t) / .05, 0, 1) * (10 ** (db / 20) - 1) * band(y, lo, hi, .1)
    if 'low' in c: y = y + (10 ** (c['low'] / 20) - 1) * band(y, 20, 60, .1)  # lowest octave, dB
    if 'gate' in c:  # [Hz, dB against the whole, dB down]: what stays above this pitch between the effects goes away (references: -75 dB)
        hz, th, dn = c['gate']; p = band(y, hz, 16000, .1); e = np.sqrt(np.convolve(p ** 2, np.ones(2205) / 2205, 'same')) + 1e-9; q = 20 * np.log10(e / np.sqrt((y ** 2).mean())); y = y + p * (10 ** (-dn * np.clip((th - q) / 8, 0, 1) / 20) - 1)
    return wide(y, c.get('width', -3.))


def rumble(y, c):
    """the cuts below 76 Hz (trim.py --low) come last: the limiter and the moving levels make new rumble out of clean tones"""
    t = np.arange(len(y)) / SR
    for lo, hi in {(q[2], q[3]) for q in c.get('last', []) if q[-1] == 'low'}:
        g = np.zeros(int(len(y) / SR) + 2)
        for a, z, l, h, db, *_ in (q for q in c['last'] if q[-1] == 'low' and q[2] == lo): g[int(a):int(z)] = db
        w = 10 ** (np.interp(t, np.arange(len(g)) + .5, g) / 20) - 1
        y = y + np.stack([band(y[:, j], lo, hi - 4 * (hi > 60), .018) * w for j in range(2)], 1)
    return y


if __name__ == '__main__':
    film, cues, out = sys.argv[1:4]; C = json.load(open(cues)); x = build(C); target = -14.1
    tmp = tempfile.mkdtemp(); w = os.path.join(tmp, 'a.wav'); gain = 1.
    for _ in range(4):
        y = limit(np.tanh(x * gain * 1.1) / 1.1 * (.86 if 'top' not in C else .93), C.get('top', .80)); y = rumble(y, C); pcm = (np.clip(y, -1, 1) * 32767).astype('<i2').tobytes()
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', w], input=pcm, check=True)
        L, pk = lufs(w); gain *= 10 ** ((target - L) / 20)
        if abs(target - L) < .15: break
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', film, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    print(os.path.basename(out), 'LUFS', L, 'peak dB', pk)
