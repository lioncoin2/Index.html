"""Compare our video with the reference, on the numbers style_profile.py measured.

Usage: python3 -I compare_profiles.py REF/profile.json OURS/profile.json
Prints one line per number: reference, ours, difference. It gives no verdict: a close number does not
prove the drawing looks alike. The judge still has to look at the frames.
"""
import json, sys


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def nearest(c, pal):
    return min((sum((a - b) ** 2 for a, b in zip(rgb(c), rgb(p))) ** .5, p) for p, _ in pal)


def get(d, *ks):
    for k in ks:
        d = d.get(k) if isinstance(d, dict) else None
    return d


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a, b = (json.load(open(p)) for p in sys.argv[1:])
    da, db = a['meta']['duration_s'], b['meta']['duration_s']
    rows = [('size', a['meta']['size'], b['meta']['size']), ('duration_s', da, db),
            ('hard cuts per 10 s', round(a['motion']['hard_cut_count'] / da * 10, 2),
             round(b['motion']['hard_cut_count'] / db * 10, 2))]
    for name, ks in [('transitions per 10 s', ('motion', 'transitions_per_10s')), ('mean motion', ('motion', 'mean_diff')),
                     ('median motion', ('motion', 'median_diff')), ('accent pixels %', ('accent_pixel_share_pct',)),
                     ('loudness LUFS', ('audio', 'lufs_integrated')), ('loudness range LU', ('audio', 'lra_lu')),
                     ('speech words/s', ('speech', 'words_per_s'))]:
        rows.append((name, get(a, *ks), get(b, *ks)))
    for s, d in ((a, da), (b, db)):
        br = s['motion']['brightness_per_second']
        s['_br'] = round(sum(br) / len(br), 1)
    rows.append(('mean brightness 0-255', a['_br'], b['_br']))
    for n, x, y in rows:
        num = isinstance(x, (int, float)) and isinstance(y, (int, float))
        print(f'{n:24} ref={x!s:12} ours={y!s:12}' + (f' diff={y - x:+.2f}' if num else ''))
    print('\nreference colour -> nearest colour in ours (RGB distance, 0 = same, 441 = opposite)')
    for key in ('palette_dominant', 'palette_accent_saturated'):
        for c, share in a.get(key) or []:
            if b.get(key):
                dist, p = nearest(c, b[key])
                print(f'  {key[8:]:18} {c} ({share}%) -> {p}  distance {dist:.0f}')


if __name__ == '__main__':
    main()
