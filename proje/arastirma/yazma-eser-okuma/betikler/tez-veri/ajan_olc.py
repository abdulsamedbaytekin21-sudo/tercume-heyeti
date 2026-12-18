"""Opus ajan çıktısını, satır numaralı tezden gelen kesin satır bölmesiyle (mod A) karşılaştırır. Kullanım: python ajan_olc.py TEZNO"""
import sys,json,glob,re,os
from rapidfuzz.distance import Levenshtein as LV
tez=sys.argv[1]; K='/home/user/veri/tezveri'; AJ=__import__('os').environ.get('AJAN_KOK','ajan')
KUTU=json.load(open(f'{K}/{AJ}/{tez}/kutular.json'))
D=[json.loads(l) for l in open(f'{K}/{tez}/hizali.jsonl')]
def n(s): return re.sub(r'\s+',' ',re.sub(r'[^\w\s]','',s.lower())).strip()
tam=yakin=yanlis=atla=eslesmeyen=0
for f in sorted(glob.glob(f'{K}/{AJ}/{tez}/cikti_*.jsonl')):
    for l in open(f):
        c=json.loads(l)
        if c.get('durum')!='satir': atla+=1; continue
        k=KUTU[c['ad']]; k=k['kutu'] if isinstance(k,dict) else k; sayfa=c['ad'].split('_')[1]; yc=(k[1]+k[3])/2
        aday=[d for d in D if d['sayfa']==sayfa and d['kutu'][1]<=yc<=d['kutu'][3]]
        if not aday: eslesmeyen+=1; print('?? doğrusu yok',c['ad'],c['latin'][:50]); continue
        d=min(aday,key=lambda d:abs((d['kutu'][1]+d['kutu'][3])/2-yc)); s=LV.normalized_similarity(n(c['latin']),n(d['latin']))
        if s>=0.97: tam+=1
        elif s>=0.8: yakin+=1; print(f'~ {c["ad"]} {s:.2f} [{c.get("guven")}]\n    ajan : {c["latin"]}\n    doğru: {d["latin"]}')
        else: yanlis+=1; print(f'X {c["ad"]} {s:.2f} [{c.get("guven")}]\n    ajan : {c["latin"]}\n    doğru: {d["latin"]}')
print(f'tam {tam}, yakın {yakin}, yanlış {yanlis}, doğrusu bulunamayan {eslesmeyen}, atlanan {atla}')
