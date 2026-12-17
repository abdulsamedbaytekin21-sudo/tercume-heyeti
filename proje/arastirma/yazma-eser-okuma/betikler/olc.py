"""CER hesapla: tahmin (.pred.txt) ile doğru metin (.gt.txt) karşılaştırması.
Ham CER ve harekesiz/normalize CER verir."""
import sys, glob, os, re, unicodedata, json
HAREKE = re.compile('[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
def norm(s):
    s = unicodedata.normalize('NFC', s)
    s = HAREKE.sub('', s)
    s = re.sub('[إأآٱ]', 'ا', s)
    s = s.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ','و').replace('ئ','ي')
    s = re.sub(r'[^\w\s]', '', s)
    return ' '.join(s.split())
def ed(a, b):
    prev = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j]+1, cur[j-1]+1, prev[j-1]+(ca != cb)))
        prev = cur
    return prev[-1]
d, suffix = sys.argv[1], sys.argv[2]
REV = len(sys.argv) > 3 and sys.argv[3] == "ters"
tot = {'ham': [0, 0], 'norm': [0, 0]}
for gt in glob.glob(os.path.join(d, '*.gt.txt')):
    pr = gt[:-7] + suffix
    if not os.path.exists(pr): continue
    g = open(gt, encoding='utf-8').read().strip(); p = open(pr, encoding="utf-8").read().strip()[::-1] if REV else open(pr, encoding="utf-8").read().strip()
    g0 = ' '.join(unicodedata.normalize('NFC', g).split()); p0 = ' '.join(unicodedata.normalize('NFC', p).split())
    tot['ham'][0] += ed(p0, g0); tot['ham'][1] += len(g0)
    gn, pn = norm(g), norm(p)
    tot['norm'][0] += ed(pn, gn); tot['norm'][1] += len(gn)
print(json.dumps({k: round(100*v[0]/max(v[1],1), 2) for k, v in tot.items()}))
