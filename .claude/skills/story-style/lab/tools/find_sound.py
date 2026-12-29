"""find_sound.py : real recorded sounds with an open licence, from the question to a file that sound.py plays.

  find_sound.py search "cough" [--source fsd|openverse|commons|all] [--max 8] [--long 12] [--by]
        asks, writes the list, downloads the candidates to CACHE/<question>/ and measures each one (length, loudest moment, number of hits, brightness, noise floor)
  find_sound.py keep NAME CACHE_FILE [--from S] [--to S] [--hit first|loudest] [--says "a man coughing"]
        cuts it, makes it mono, equally loud, and files it as sounds/NAME.ogg with source, author and licence in sounds/CREDITS.json
  find_sound.py list | check        what is filed; check = every file has a licence and can be read

Only CC0 and public domain by default. --by also allows CC BY: then the author must be named wherever the film is shown, and CREDITS.json says so. NC, ND and SA are never taken.
fsd (first choice): FSD50K, 51,197 Freesound recordings whose labels people checked, licence noted per recording; the lists (31 MB) come once, then the search runs here without any limit. It looks in title, tags and label ("Cough", "Gasp", "Trickle_and_dribble", "Squeak", "Thump_and_thud" ...: `labels` prints all 200).
openverse: far more sounds, but few questions. commons: often busy.
Openverse without a key: 10 searches a day for the whole address (measured: header x-ratelimit-limit-anon_search), shared with others. With OPENVERSE_CLIENT_ID and OPENVERSE_CLIENT_SECRET in the environment it uses a key.
Every answer is kept in CACHE, so the same question is asked only once. 429 = wait; the tool says how long and does not go around it.
CACHE = $SOUND_CACHE or ~/.cache/story-style-sounds. Needs numpy and ffmpeg."""
import argparse, csv, hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.environ.get('SOUND_LIB') or os.path.join(HERE, '..', 'sounds'); CREDITS = os.path.join(LIB, 'CREDITS.json')
CACHE = os.environ.get('SOUND_CACHE', os.path.expanduser('~/.cache/story-style-sounds')); SR = 44100
UA = {'User-Agent': 'sound-finder/1.0'}; FREE = ('cc0', 'pdm', 'public domain', 'pd')
HOSTS = ('huggingface.co', 'freesound.org', 'wikimedia.org', 'openverse.org', 'jamendo.com')  # sounds are fetched only from the sources the two services point to


def get(url, data=None, head=None, limit=40_000_000):
    for go in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, {**UA, **(head or {})}), timeout=60) as r: return r.read(limit)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            wait = int(e.headers.get('retry-after') or 30)
            if go or wait > 90: raise SystemExit(f'{urllib.parse.urlsplit(url).netloc}: the limit is reached, free again in {wait // 3600} h {wait % 3600 // 60} min. Use the other --source, a key, or the sounds already filed (list).')
            time.sleep(wait + 1)


def asked(name, ask):  # each question once
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, hashlib.sha1(name.encode()).hexdigest()[:16] + '.json')
    if os.path.exists(p): return json.load(open(p))
    d = ask()
    if 'error' in d: raise SystemExit(f"{name.split('|')[0]}: {d['error'].get('info', 'error')}")  # never keep "too busy" as if it were an answer
    json.dump(d, open(p, 'w')); return d


FSD = 'https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/'
def fsd_file(f):
    p = os.path.join(CACHE, 'fsd', os.path.basename(f)); os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p): b = get(FSD + f); open(p + '.part', 'wb').write(b); os.replace(p + '.part', p)
    return p


def fsd(q, long, by):
    words = [w for w in re.split(r'\W+', q.lower()) if w]; out = []
    for part in ('dev', 'eval'):
        lab = {r[0]: r[1] for r in csv.reader(open(fsd_file(f'labels/{part}.csv')))}
        for k, v in json.load(open(fsd_file(f'metadata/{part}_clips_info_FSD50K.json'))).items():
            l = v['license']; l = 'cc0' if 'publicdomain' in l else 'by' if '/by/' in l else 'nc'
            if not allowed(l, by): continue
            L = lab.get(k, '').lower().split(','); T = v['title'].lower(); G = [t.lower() for t in v['tags']]; n = 0
            for w in words: n += 3 * any(w == x or w in x.split('_') for x in L) + 2 * bool(re.search(r'\b' + re.escape(w), T)) + (w in G)
            if n and all(any(w in x for x in L) or w in T or w in G or w in v['description'].lower() for w in words): out.append((-n, len(L), k, part, v, l))
    for n, _, k, part, v, l in sorted(out, key=lambda r: r[:3]):
        yield dict(title=v['title'], url=f'{FSD}clips/{part}/{k}.wav', page=f'https://freesound.org/s/{k}/', author=v['uploader'], licence=l, licence_url=v['license'], dur=0, via='freesound, from FSD50K')


def labels(o):
    print(*sorted(r[1] for r in csv.reader(open(fsd_file('labels/vocabulary.csv')))), sep='\n')


def openverse(q, long, by):
    def ask():
        h = {}; i, s = os.environ.get('OPENVERSE_CLIENT_ID'), os.environ.get('OPENVERSE_CLIENT_SECRET')
        if i and s: h = {'Authorization': 'Bearer ' + json.loads(get('https://api.openverse.org/v1/auth_tokens/token/', urllib.parse.urlencode({'grant_type': 'client_credentials', 'client_id': i, 'client_secret': s}).encode()))['access_token']}
        return json.loads(get('https://api.openverse.org/v1/audio/?' + urllib.parse.urlencode({'q': q, 'license': 'cc0,pdm' + (',by' if by else ''), 'page_size': 20, 'format': 'json'}), head=h))
    for r in asked(f'ov|{q}|{by}', ask).get('results', []):
        yield dict(title=r.get('title') or '', url=r['url'], page=r.get('foreign_landing_url'), author=r.get('creator') or '', licence=r['license'], licence_url=r.get('license_url'), dur=(r.get('duration') or 0) / 1000, via='openverse/' + str(r.get('source')))


def commons(q, long, by):
    tag = lambda s: re.sub(r'<[^>]+>', '', s or '').strip()
    d = asked(f'wm|{q}', lambda: json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': q + ' filetype:audio', 'gsrnamespace': 6, 'gsrlimit': 50, 'prop': 'imageinfo', 'iiprop': 'url|size|mime|extmetadata'}))))
    for p in sorted(d.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 0)):
        i = p['imageinfo'][0]; m = i.get('extmetadata', {}); g = lambda k: tag(m.get(k, {}).get('value'))
        yield dict(title=p['title'][5:], url=i['url'], page=i.get('descriptionurl'), author=g('Artist')[:80], licence=g('LicenseShortName'), licence_url=g('LicenseUrl'), dur=i.get('duration') or 0, via='wikimedia commons')


def allowed(l, by):
    l = l.lower().strip(); return l in FREE or l.startswith(('cc0', 'public domain', 'pd-')) or (by and (l == 'by' or bool(re.fullmatch(r'cc by \d\.\d( \w+)?', l))))


def load(p, a=0, d=None):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float); return x[int(a * SR):None if d is None else int((a + d) * SR)]


def look(x):  # what can be said about a sound without ears
    w = 441; n = len(x) // w
    if n < 3: return None
    e = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-6); e = np.convolve(np.pad(e, 1, mode='edge'), np.ones(3) / 3, 'valid'); top = e.max(); hits = []; ready = True
    for i, v in enumerate(e):  # a hit: rises above -14 dB from the top after having been under -24 dB
        if ready and v > top - 14: hits.append(round(i * .01, 2)); ready = False
        elif v < top - 24: ready = True
    X = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); s = lambda a, b: 100 * X[(f >= a) & (f < b)].sum() / (X.sum() + 1e-12)
    return dict(seconds=round(len(x) / SR, 2), loudest=round(int(e.argmax()) * .01, 2), hits=hits[:12], floor=round(float(np.percentile(e, 5) - top), 1), clipped=bool((np.abs(x) > .999).mean() > .0005), low=round(s(0, 250)), mid=round(s(250, 2000)), high=round(s(2000, 20000)))


def search(o):
    d = os.path.join(CACHE, re.sub(r'\W+', '_', o.q.lower())); os.makedirs(d, exist_ok=True); rows = []; seen = 0
    for name in (['fsd', 'openverse', 'commons'] if o.source == 'all' else [o.source]):
        try:
            for r in globals()[name](o.q, o.long, o.by):
                seen += 1
                if len(rows) < o.max and allowed(r['licence'], o.by) and 0 <= r['dur'] <= o.long and (urllib.parse.urlsplit(r['url']).hostname or '').endswith(HOSTS): rows.append(r)
        except SystemExit as e: print(e)
    for k, r in enumerate(rows):
        p = os.path.join(d, f'{k:02d}_' + hashlib.sha1(r['url'].encode()).hexdigest()[:8] + os.path.splitext(urllib.parse.urlsplit(r['url']).path)[1][:5])
        try:
            if not os.path.exists(p): b = get(r['url']); open(p, 'wb').write(b); time.sleep(.3)
            m = look(load(p))
        except (Exception, SystemExit) as e: print(f'{k:02d} not readable: {e}'); continue
        if not m or m['seconds'] > o.long: continue
        json.dump({**r, 'measured': m}, open(p + '.json', 'w'), indent=1); print(f"{p}\n   {r['title'][:70]} | {r['licence']} | {r['via']}\n   {m}")
    print(f'{seen} found, {len(rows)} looked at, only allowed licences; shown: at most {o.long} s')


def keep(o):
    r = json.load(open(o.file + '.json')); x = load(o.file, o.a, None if o.b is None else o.b - o.a); X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); x = np.fft.irfft(X / np.sqrt(1 + (45 / np.maximum(f, 1)) ** 8), len(x))  # rumble of the room
    m = look(x); n = min(int(.004 * SR), len(x) // 4); z = min(int(.05 * SR), len(x) // 4); x[:n] *= np.linspace(0, 1, n); x[-z:] *= np.linspace(1, 0, z); x /= np.abs(x).max() + 1e-9
    os.makedirs(LIB, exist_ok=True); p = os.path.join(LIB, o.name + '.ogg'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '5', p], input=(x * .9).astype('<f4').tobytes(), check=True)
    C = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}
    C[o.name] = {k: r[k] for k in ('title', 'author', 'licence', 'licence_url', 'page', 'via')} | dict(cut=[o.a, o.b], hit=m['hits'][0] if o.hit == 'first' and m['hits'] else m['loudest'], seconds=m['seconds'], says=o.says, must_name_author=not allowed(r['licence'], False))
    json.dump(C, open(CREDITS, 'w'), indent=1, ensure_ascii=False, sort_keys=True); print(p, C[o.name])


def shelf(o):
    C = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}; bad = 0
    for k, c in C.items():
        p = os.path.join(LIB, k + '.ogg'); ok = os.path.exists(p) and bool(c['licence']) and look(load(p)) is not None; bad += not ok
        print(f"{'ok ' if ok else 'BAD'} {k:18} {c['seconds']:5} s, hit at {c['hit']} s | {c['licence']}{' (NAME THE AUTHOR)' if c['must_name_author'] else ''} | {c['title'][:50]} | {c['page']}")
    for f in os.listdir(LIB) if os.path.isdir(LIB) else []:
        if f.endswith('.ogg') and f[:-4] not in C: print('BAD', f, 'has no licence entry'); bad += 1
    print(len(C), 'sounds,', bad, 'faults'); sys.exit(1 if bad else 0)


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = a.add_subparsers(required=True)
    q = s.add_parser('search'); q.add_argument('q'); q.add_argument('--source', default='fsd', choices=['fsd', 'openverse', 'commons', 'all']); q.add_argument('--max', type=int, default=8); q.add_argument('--long', type=float, default=12); q.add_argument('--by', action='store_true'); q.set_defaults(f=search)
    q = s.add_parser('keep'); q.add_argument('name'); q.add_argument('file'); q.add_argument('--from', dest='a', type=float, default=0); q.add_argument('--to', dest='b', type=float); q.add_argument('--hit', default='first', choices=['first', 'loudest']); q.add_argument('--says', help='what it is, in English words: tools/ear.py shelf listens whether that is true'); q.set_defaults(f=keep)
    s.add_parser('labels').set_defaults(f=labels)
    for n in ('list', 'check'): s.add_parser(n).set_defaults(f=shelf)
    o = a.parse_args(); o.f(o)
