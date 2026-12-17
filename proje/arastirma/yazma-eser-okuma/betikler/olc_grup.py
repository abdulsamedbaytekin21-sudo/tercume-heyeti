"""Grup (alt klasör) başına ham ve normalize CER. Tahmin Kraken görsel sırasında, ters çevrilir."""
import sys, glob, os, re, unicodedata, json
HAREKE = re.compile('[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
def norm(s):
    s = unicodedata.normalize('NFC', s); s = HAREKE.sub('', s)
    s = re.sub('[إأآٱ]', 'ا', s)
    s = s.replace('ى','ي').replace('ی','ي').replace('ة','ه').replace('ک','ك').replace('ؤ','و').replace('ئ','ي').replace('ۀ','ه')
    s = re.sub(r'[^\w\s]', '', s); s = re.sub(r'[0-9٠-٩۰-۹]', '', s)
    return ' '.join(s.split())
def ed(a, b):
    prev = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j]+1, cur[j-1]+1, prev[j-1]+(ca != cb)))
        prev = cur
    return prev[-1]
kok, suf = sys.argv[1], sys.argv[2]; sonuc = {}
for d in sorted(glob.glob(kok + '/*/')):
    t = {'ham': [0, 0], 'norm': [0, 0]}; n = 0
    for gt in glob.glob(d + '*.gt.txt'):
        pr = gt[:-7] + suf
        if not os.path.exists(pr): continue
        g = open(gt, encoding='utf-8').read().strip(); p = open(pr, encoding='utf-8').read().strip(); p = p if (len(sys.argv) > 3 and sys.argv[3] == 'duz') else p[::-1]
        if not g: continue
        g0 = ' '.join(unicodedata.normalize('NFC', g).split()); p0 = ' '.join(unicodedata.normalize('NFC', p).split())
        t['ham'][0] += ed(p0, g0); t['ham'][1] += len(g0)
        gn, pn = norm(g), norm(p); t['norm'][0] += ed(pn, gn); t['norm'][1] += len(gn); n += 1
    sonuc[os.path.basename(d.rstrip('/'))] = {'satir': n, **{k: round(100*v[0]/max(v[1], 1), 1) for k, v in t.items()}}
for k, v in sonuc.items(): print(k, v)
