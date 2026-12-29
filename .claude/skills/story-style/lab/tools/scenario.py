#!/usr/bin/env python3
"""scenario.py: the scenario of a film as a file, src/scenario/ID.json.
  new ID "Title: this or that?" [--pattern opening|repeat|regrow|shield|cleanup|ledger]   empty script sheet with a running stage of that pattern
  check ID          every rule of IDEAS.md and STORY.md that a machine can test; exit 1 if one is broken
  show ID           the scenario as a table to read or to show
  cues ID           the sound list cues/ID.json, made from what happens on the stage plus the lines in "sound"
Patterns and all acts: SCENARIO.md."""
import json, os, re, sys, copy
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); path = lambda i: f'{H}/src/scenario/{i}.json'; load = lambda i: json.load(open(path(i)))
CLOCK = [(0, 2.7), (2.7, 4.6), (4.6, 6.4), (6.4, 9), (9, 12.6), (12.6, 16.6), (16.6, 21.5), (21.5, 24)]
JOB = ['both ways are already running', 'the act seen from inside', 'what the act leaves behind', 'the threat arrives in both panels', 'THE TURN, then the body answers', 'worst moment / finished and calm', 'the mark of the inside, seen from outside', 'back to second 0']
flat = lambda v: v if isinstance(v, list) else []


def times(a):  # seconds at which an act of the stage does something
    k = 3 if a['do'] == 'tool' else 2; out = set()
    if 't' in a: out |= {a['t'][0], a['t'][1]}
    if 't' in a and a['do'] in ('germs', 'balls', 'jet', 'flakes', 'cells'): out |= {a['t'][0] + 1.5 * j for j in range(int((a['t'][1] - a['t'][0]) / 1.5) + 1)}  # a swarm keeps arriving
    for n, v in a.items():
        if n == 'burst': out |= {b[0] for b in v}; continue
        if n in ('t', 'at', 'to', 'from', 'r', 'via', 'die', 'leave', 'lines', 'area', 'runs', 'stream') or not isinstance(v, list): continue
        if n == 'cuts': out |= set(v); continue
        if n == 'path' and a['do'] in ('flow', 'trickle'): continue
        s = len([1 for _ in v]) and (k if n == 'path' else 2); key = [v[i:i + s] for i in range(0, len(v), s)]; out |= {q[0] for i, q in enumerate(key) if i and q[1:] != key[i - 1][1:]}
    return out


def moves(L, side):  # seconds at which money moves, signs turn or the phone acts (ledger films)
    out = {11.6} if any(m[2] > 0 for m in L[side]['moves']) else set()
    for m in L[side]['moves']: out |= {m[0] + 1.5 * j for j in range(int((m[1] - m[0]) / 1.5) + 1)} | {m[1]}
    return out | ({2.7, 3.9, 5.1, 6.4, 6.9, 8.5} if L[side].get('phone') else set()) | {15.7}


def new(i, title, pattern):
    if os.path.exists(path(i)): sys.exit(f'{path(i)} exists')
    src = load({'opening': 'blister'}.get(pattern, 'p_' + pattern)); s = copy.deepcopy(src); s.update(title=title, pattern=pattern)
    for k in ('goal', 'change', 'place', 'threat', 'because', 'hero', 'proof', 'tip', 'not_for', 'friend', 'caption'): s[k] = 'TODO'
    s['verdict'] = 'TODO better way | most get it wrong | each has its price'; s['number'] = dict(what='TODO', bad='TODO', good='TODO'); s['turn'] = dict(t=9.2, what='TODO'); s['sources'] = [dict(id=1, claim='TODO', url='TODO')]; s['sound'] = []
    s['chain'] = [dict(t=list(c), link=f'TODO because ... ({j})', bad='TODO', good='TODO', camera='TODO', sound='TODO', **({'source': 0} if 1 <= n <= 5 else {})) for n, (c, j) in enumerate(zip(CLOCK, JOB))]
    json.dump(s, open(path(i), 'w'), indent=1, ensure_ascii=False); open(f'{H}/src/{i}.js', 'w').write(f"import {{ play }} from './play.js'; export default await play('{i}');\n")
    print(f'written: src/scenario/{i}.json (fill every TODO; the stage is a running example of the pattern "{pattern}": change its places, tools and times) and src/{i}.js')


def check(i):
    s = load(i)
    if 'chain' not in s: print(f'BROKEN  {i} is only a running stage of a pattern: it has no text'); return 1
    bad = []; e = bad.append; txt = json.dumps({k: v for k, v in s.items() if k != 'stage'}, ensure_ascii=False)
    if 'TODO' in txt: e(f'{txt.count("TODO")} fields are still TODO')
    if len(s['title'].split()) > 10: e('title: more than 10 words')
    if not re.search(r'\?|؟', s['title']): e('title: not a question')
    c = s['chain']
    if [tuple(q['t'])[0] for q in c][0] != 0 or c[-1]['t'][1] != 24 or any(a['t'][1] != b['t'][0] for a, b in zip(c, c[1:])): e('chain: the seconds must run from 0 to 24 without a gap')
    inn = [q for q in c if q['t'][0] >= 2.6 and q['t'][1] <= 16.7]
    if not 5 <= len(inn) <= 7: e(f'chain: {len(inn)} links inside, needed 5 to 7')
    ids = {q['id'] for q in s['sources']}
    for q in inn:
        if 'because' not in q['link'].lower() and 'لأن' not in q['link']: e(f'link {q["t"]}: no "because", the cause is missing')
        if q.get('source') not in ids: e(f'link {q["t"]}: no source')
    for q in c:
        if q['bad'].strip() == q['good'].strip(): e(f'link {q["t"]}: both panels show the same')
    if len({re.sub(r'^www\.', '', q['url'].split('/')[2]) for q in s['sources'] if '//' in q['url']}) < 2: e('sources: two independent places are needed')
    st = s.get('stage') or {}; L = st.get('ledger'); hi = 13 if L else 10.5
    if not 8 <= s['turn']['t'] <= hi: e(f'turn: must lie between second 8 and {hi}')
    n = len(re.sub(r'#\w+', '', s['caption']).split())
    if not 55 <= n <= 110: e(f'caption: {n} words without hashtags, wanted 60 to 100')
    if re.search(r'\b(will|always|never|guaranteed)\b', re.sub(r'friend who always|always has', '', s['caption'])): e('caption: "will", "always" or "never": say can, often, sometimes')
    if len(re.findall(r'#\w+', s['caption'])) != 5: e('caption: five hashtags')
    if L:
        for side in ('bad', 'good'):
            v = L['start']; q = L[side]; t = [2.7] + sorted(moves(L, side)) + [16.6]
            for m in q['moves']:
                v += m[2]
                if v < 0: e(f'ledger, {side}: the pile falls below zero at second {m[1]}')
                if not 2.7 <= m[0] < m[1] <= 16.6: e(f'ledger, {side}: a payment lies outside 2.7 to 16.6')
            gap = [(a, b) for a, b in zip(t, t[1:]) if b - a > 4.8]; gap and e(f'ledger, {side}: nothing new between {gap}')
            n1 = re.sub(r'\D', '', q['end'][1]); ok = {str(abs(v)), str(abs(v - L['start']))}
            if n1 not in ok: e(f'ledger, {side}: the last sign says {q["end"][1]}, the pile gives {v} left or {v - L["start"]:+} in all')
        if not L.get('note'): e('ledger: a note is needed that says where the numbers come from, or that they are examples')
    elif st:
        for side, lim in (('bad', 2.0), ('good', 3.2)):
            t = sorted(x for a in flat(st['inside'].get('both')) + flat(st['inside'].get(side)) for x in times(a) if 2.7 <= x <= 16.6); t = [2.7] + t + [16.6]; gap = [(a, b) for a, b in zip(t, t[1:]) if b - a > lim]
            if gap: e(f'stage, {side} panel: nothing new between ' + ', '.join(f'{a} and {b}' for a, b in gap) + f' (limit {lim} s)')
        if not any(abs(x - s['turn']['t']) < .4 for a in st['inside']['bad'] for x in times(a)): e(f'stage: nothing happens at the turn, second {s["turn"]["t"]}')
        for side in ('bad', 'good'):
            for a in flat(st['outside'].get(side)) + flat(st['outside'].get('both')):
                for m, v in a.items():
                    if m in ('k', 'h') and isinstance(v, list) and a['do'] not in ('plaster',) and max(v[0::2]) <= 0 and abs(v[-1] - 0) > 1e-6 and a['do'] in ('blob',) : e(f'outside, {side}: a {a["do"]} of the result is still there at second 0')
    print('\n'.join('BROKEN  ' + b for b in bad) or f'{i}: all rules kept ({len(c)} links, {len(s["sources"])} sources, caption {n} words)'); return 1 if bad else 0


def show(i):
    s = load(i)
    if 'chain' not in s: return print(f'# {s["title"]}\n\nOnly a stage, no text yet.')
    print(f'# {s["title"]}\n\nCause: {s["because"]}\nThe one number: {s["number"]["what"]}: above {s["number"]["bad"]}, below {s["number"]["good"]}\nHero: {s["hero"]} | Threat for both: {s["threat"]} | Turn: second {s["turn"]["t"]}, {s["turn"]["what"]}\nProof: {s["proof"]}\n\n| second | cause | above, red | below, blue | camera | sound |\n|---|---|---|---|---|---|')
    for q in s['chain']: print(f'| {q["t"][0]} to {q["t"][1]} | {q["link"]} | {q["bad"]} | {q["good"]} | {q["camera"]} | {q["sound"]} |')
    print(f'\nCaption:\n{s["caption"]}\n\nSources:'); [print(f'{q["id"]}. {q["claim"]}: {q["url"]}') for q in s['sources']]


def cues_ledger(i, s, L):
    q = json.load(open(f'{H}/cues/v3.json')); out = [['whoosh', 2.5, .35], ['whoosh', 17.0, .45], ['thud', 17.78, .8], ['fail', 17.85, .3], ['chime', 18.4, .35], ['shimmer', 18.8, .22, {'d': 2.6}], ['whoosh', 22.2, .4], ['flutter', 22.2, .25, {'d': 1.4}]]; back = False
    for side, g in (('bad', 1), ('good', .7)):
        for m in L[side]['moves']:
            d = round(m[1] - m[0], 2); n = max(3, int(d / .42)); up = m[2] > 0; back |= up; out += [['flutter', m[0], round(.22 * g, 2), {'d': d, 'rate': 8, 'g': .06}], ['cash', round(m[1] - .1, 2), round(.4 * g, 2)]] + [['pop', round(m[0] + .3 + j * d / n, 2), round(.17 * g, 2), {'f': round((660 if up else 1319) * 2 ** ((j if up else -j) / 6))}] for j in range(n)]
        if L[side].get('phone'): out += [['tick', round(3.25 + .3125 * j, 3), .25] for j in range(len(L[side]['phone']['typed']))] + [['pop', 5.4, .15], ['pop', 6.6, .25, {'f': 1319}], ['whoosh', 8.75, .4, {'d': .5}]]
    if back: out += [['whoosh', 11.5, .4], ['thud', 12.13, .85]]
    if not L.get('stays'): out += ([['motor', 16.0, .5, {'d': 1.1}], ['motor', 22.8, .4, {'d': 1.0, 'up': False}]] if L.get('thing', 'mower') == 'mower' else [['whoosh', 15.9, .4]]) + [['thud', 23.33, .85]]
    q['cues'] = sorted(out + s.get('sound', []), key=lambda c: c[1]); json.dump(q, open(f'{H}/cues/{i}.json', 'w')); print(f'cues/{i}.json: {len(q["cues"])} sounds (ledger)')


def flat_tiles(q):  # tone balance of the ear film without its course in time: that one belongs to its own story and would swallow the effects of another film (a scrape at 5.9 s came out 25 dB too soft)
    m = [max(-14, min(6, sorted(c)[len(c) // 2])) for c in zip(*q)]; return [m] * len(q)


def cues(i):
    s = load(i); st = s['stage']
    if 'ledger' in st: return cues_ledger(i, s, st['ledger'])
    out = [['whoosh', 2.5, 1.4, {'hi': 700}], ['boom', 2.7, .9], ['whoosh', 16.4, 1.2, {'hi': 700}], ['boom', 16.6, .8], ['riser', 22.3, .32, {'d': 1.6}], ['whoosh', 23.35, 1.3, {'d': .6}]]; add = lambda n, t, v, **o: out.append([n, round(t % 24, 2), v] + ([o] if o else []))
    TOOL = {'needle': ('pop', .4), 'swab': ('squish', .4), 'tweezers': ('pluck', .5), 'scissors': ('snip', .5), 'razor': ('scrape', .35), 'finger': ('squish', .4), 'claw': ('scrape', 0), 'nail': ('scrape', 0)}; used = []
    for place in ('outside', 'inside'):
        for side in ('bad', 'good', 'both'):
            g = .75 if side == 'good' else 1
            for a in flat(st[place].get(side)):
                d = a['do']; ts = sorted(times(a)); k = (a.get('t') or ts or [0, 0]); f = lambda t: t
                if d == 'tool':
                    p = a['path']; w = 4 if place == 'outside' else 3; stop = [p[j:j + w] for j in range(0, len(p), w)]; m = min(range(len(stop)), key=lambda j: stop[j][2]) if len(stop) > 2 else 0; n, v = TOOL[a['kind']]; add(n, stop[m][0], v * g, **({'d': round(max(.4, stop[-2][0] - stop[m][0]), 2)} if n == 'scrape' else {})); add('whoosh', stop[0][0], .2 * g, d=.4)
                elif d == 'scratch' and len(a['k']) > 2: add('scrape', a['k'][0], 1.2 * g, d=round(a['k'][2] - a['k'][0] + .15, 2))
                elif d == 'scrape': add('scrape', a['k'][0], 1.2 * g, d=round(a['k'][2] - a['k'][0], 2)); add('thud', a['k'][0] + .05, .25 * g)
                elif d == 'nerve': [add('shimmer', a['k'][j], .16 * g, d=round(min(3., a['k'][j + 2] - a['k'][j] + 1), 1)) for j in range(0, len(a['k']) - 3, 2) if a['k'][j + 3] - a['k'][j + 1] > .2]
                elif d == 'mosquito': add('buzz', a['t'][0], .5 * g, d=round(a['t'][1] - a['t'][0] + .1, 2), f=560); add('buzz', a['t'][2], .5 * g, d=round(a['t'][3] - a['t'][2], 2), f=620); add('tick', a['t'][1] + .1, .3 * g)
                elif d == 'pack': land = min(zip(a['up'][1::2], a['up'][0::2]))[1]; add('smack', land, 3. * g); add('thud', land, 1.1 * g)
                elif d == 'ice': add('crackle', a['k'][0] + .1, .12 * g, d=4, rate=5); add('chime', a['k'][0], .16 * g, notes=(1568, 2093))
                elif d == 'germs': add('germs', a['t'][0], .55 * g, d=round(a['t'][1] - a['t'][0] + 1, 1), rate=min(5, max(3, a.get('n', 40) // 8)))
                elif d == 'cells': add('cells', a['t'][0], .45 * g, d=round(a['t'][1] - a['t'][0] + 1.5, 1), rate=4)
                elif d in ('balls', 'drops', 'jet'): n = 4 if d == 'drops' else 5; d == 'jet' and add('squish', a['t'][0], .35 * g, d=.7); [add('drip', a['t'][0] + (a['t'][1] - a['t'][0]) * j / n, .25 * g) for j in range(n)]
                elif d == 'flakes': add('crackle', a['t'][0], .25 * g, d=round(a['t'][1] - a['t'][0] + .6, 1), rate=22)
                elif d in ('sheet', 'plaster') and ts: up = a.get('up'); add('thud', up[-1 - (len(up) > 4 and place == 'inside')*4 - 1] if isinstance(up, list) and len(up) >= 6 else ts[min(1, len(ts) - 1)], .9 * g)
                elif d in ('blob', 'plug') and place == 'inside' and ts: add('squish', ts[0], .35 * g, d=.6)
                elif d == 'hole': [add('squish', t, .4 * g, d=.45) for t in ts[:1]]
                elif d == 'hair': [add('snip', t, .45 * g) for t in a.get('cuts', [])]; isinstance(a.get('lift'), list) and add('pluck', ts[-1] - .3, .45 * g)
                elif d == 'layer' and ts: add('sizzle', ts[0], .15 * g, d=3)
    KEEP = {'whoosh', 'boom', 'riser', 'scrape', 'snip', 'pluck', 'pop', 'buzz', 'thud'}; q = s.get('quiet', .3); T0 = s['turn']['t'] + .1; LATE = {'germs': .7, 'drip': .8, 'cells': .8, 'squish': 1.}  # in the references it is still between the effects (800 to 2500 Hz: -60 to -70 dB); what only accompanies stays far below what happens
    out = [[n, t, round(v * (1 if n in KEEP else LATE[n] if n in LATE and T0 < t < 16 else q), 3)] + o for n, t, v, *o in out]
    for j, c in enumerate(sorted((c for c in out if c[0] == 'scrape'), key=lambda c: c[1])): c[2:] = [c[2] * 1.8, {**(c[3] if len(c) > 3 else {}), 'grain': 1, 'f': 1450 + 170 * (j * 3 % 5), 'rate': 17 + 2 * (j * 5 % 7), 'd': round((c[3] if len(c) > 3 else {}).get('d', .5) * (.62, .9, .74)[j % 3], 2)}]  # no stroke sounds like the one before
    T = s['turn']['t']; add('thud', T, .65); [add('pop', round(T + .85 + .42 * j + .07 * (j * 5 % 3), 2), .42 + .08 * (j % 3), f=(1568, 1760, 2093, 1760, 2349)[j % 5]) for j in range(14)]; add('riser', T - 1.4, .14, d=1.3); base = json.load(open(f'{H}/cues/ear.json'))
    q = {k: base[k] for k in ('eq', 'dur', 'dip', 'tune', 'pulse', 'beat', 'swell') if k in base}; last = max([x for a in st['inside']['bad'] for x in times(a) if x < 16] or [14]); first = round(T + .8, 2)
    q.update(cast=s.get('cast', True), key=s.get('key', 0), cues=sorted(out + s.get('sound', []), key=lambda c: c[1]), beats=[first, round(first + .8 * int((15.7 - first) / .8), 2), 1.0], hold=[[4.0, T - 1.35, 98, .3, 110], [T - 1.35, T - .05, 110, .5, 196], [17.1, 18.4, 123, .5, 98], [18.3, 19.3, 98, .6], [19.2, 20.1, 103.83, .42], [20.0, 21.95, 98, .13], [21.85, 22.6, 147, .4, 175], [22.6, 24.1, 103.83, .45]], tiles=flat_tiles(base['tiles']), dark=100, duck=.3, gate=[1700, -33, 18], low=-4, even=.25, still=[[T - .85, T - .22, 25, 330, -14]], steady=[[T + .1, 16.3, 95, 310, .85]], fill=[*base['fill'][:1], [-19] * 5 + [-16.5] * 28 + [-18.5] * 12 + [-21] * 3, [-90] * 48], bands=[[-1, 25, 500, 2000, -5]]); q.update(s.get('mix', {}))
    json.dump(q, open(f'{H}/cues/{i}.json', 'w')); print(f'cues/{i}.json: {len(q["cues"])} sounds, drum from {q["beats"][0]} to {q["beats"][1]}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    if a[0] == 'new': new(a[1], a[2], a[a.index('--pattern') + 1] if '--pattern' in a else 'opening')
    else: sys.exit({'check': check, 'show': show, 'cues': cues}[a[0]](a[1]))
