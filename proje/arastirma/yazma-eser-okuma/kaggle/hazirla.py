"""Eğitim verisini hazırlar: AraMS-28k-HTR (train/val) + Baybars (train/validation, yalnız ana metin).
Kullanım: python hazirla.py ARAMS_KOK BAYBARS_PARQUET_KLASORU CIKTI_KLASORU
Çıktı: CIKTI/{arams,baybars}/*.png + .gt.txt, CIKTI/train.txt, CIKTI/val.txt, CIKTI/rapor.json"""
import sys, os, csv, glob, json, re, unicodedata, collections, io
from PIL import Image
arams, bay, out = sys.argv[1:4]
os.makedirs(out + '/arams', exist_ok=True); os.makedirs(out + '/baybars', exist_ok=True)
rap = collections.Counter(); liste = {'train': [], 'val': []}
LATIN = re.compile('[A-Za-z]')
def uygun(t, w, h, kaynak):
    t = ''.join(unicodedata.normalize('NFKC', c) if '\ufb50' <= c <= '\ufeff' else c for c in (t or ''))  # sunum biçimleri -> temel harf
    t = ' '.join(unicodedata.normalize('NFC', t).split())
    if len(t) < 3: rap[kaynak + ':kisa_metin'] += 1; return None
    if len(t) > 250: rap[kaynak + ':uzun_metin'] += 1; return None
    if LATIN.search(t): rap[kaynak + ':latin_harf'] += 1; return None
    if h < 16 or w < 30: rap[kaynak + ':kucuk_resim'] += 1; return None
    if w / max(len(t), 1) < 2: rap[kaynak + ':resim_metne_gore_dar'] += 1; return None
    return t
# AraMS: kendi train/val bölümü; test kitapları (03, 05, 09) hiç alınmaz
for r in csv.DictReader(open(os.path.join(arams, 'metadata.csv'), encoding='utf-8')):
    if r['split'] not in ('train', 'val'): continue
    p = os.path.join(arams, 'images', os.path.basename(r['img_path']))
    try: w, h = Image.open(p).size
    except Exception: rap['arams:resim_yok'] += 1; continue
    t = uygun(r['gt_text'], w, h, 'arams')
    if not t: continue
    hedef = f"{out}/arams/{os.path.basename(p)}"
    if not os.path.exists(hedef): os.symlink(os.path.abspath(p), hedef)
    open(hedef[:-4] + '.gt.txt', 'w', encoding='utf-8').write(t)
    liste[r['split']].append(hedef); rap['arams:' + r['split']] += 1
# Baybars: train -> train, validation -> val; test bölümü hiç alınmaz
import pyarrow.parquet as pq
for f in sorted(glob.glob(bay + '/*.parquet')):
    sp = 'val' if 'validation' in f else 'train'
    for i, r in enumerate(pq.read_table(f).to_pylist()):
        if r['region_type'] != 'MainText': rap['baybars:kenar_notu_atlandi'] += 1; continue
        b = r['image']['bytes']; w, h = Image.open(io.BytesIO(b)).size
        t = uygun(r['transcription'], w, h, 'baybars')
        if not t: continue
        hedef = f"{out}/baybars/{os.path.basename(f)[:5]}{sp}_{r['manuscript_name']}_{r['image_name']}_{i:05d}.png"
        open(hedef, 'wb').write(b); open(hedef[:-4] + '.gt.txt', 'w', encoding='utf-8').write(t)
        liste[sp].append(hedef); rap['baybars:' + sp] += 1
for sp, l in liste.items(): open(f'{out}/{sp}.txt', 'w').write('\n'.join(l) + '\n')
harf = collections.Counter()
for sp in liste:
    for p in liste[sp]: harf.update(open(p[:-4] + '.gt.txt', encoding='utf-8').read())
json.dump({'sayilar': rap, 'karakter_sayisi': len(harf), 'karakterler': dict(harf.most_common())}, open(f'{out}/rapor.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(dict(rap))
