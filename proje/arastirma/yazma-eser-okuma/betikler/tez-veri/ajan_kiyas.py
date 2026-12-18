"""İki ajan çıktısını (ör. Opus ve Sonnet) aynı sayfalarda karşılaştırır. Kullanım: python ajan_kiyas.py KOK_A KOK_B TEZNO..."""
import sys,json,glob,os,re,unicodedata
from rapidfuzz.distance import Levenshtein as LV
K='/home/user/veri/tezveri'; A,Bk=sys.argv[1],sys.argv[2]
HAR=re.compile(r'[\u064B-\u0652\u0670\u0640\u0653-\u065F]')
def ar(s): return re.sub(r'\s+',' ',HAR.sub('',unicodedata.normalize('NFC',s or '')).replace('ک','ك').replace('ی','ي').replace('ى','ي')).strip()
def la(s): return re.sub(r'\s+',' ',re.sub(r'[^\w\s]','',(s or '').lower())).strip()
def oku(kok,tez):
    D={}
    for f in glob.glob(f'{K}/{kok}/{tez}/cikti_*.jsonl'):
        for l in open(f):
            try: c=json.loads(l)
            except Exception: continue
            if c.get('ad'): D[c['ad']]=c
    return D
for tez in sys.argv[3:]:
    a,b=oku(A,tez),oku(Bk,tez); sa={k for k,v in a.items() if v.get('durum')=='satir'}; sb={k for k,v in b.items() if v.get('durum')=='satir'}
    ort=sorted(sa&sb); print(f'\n== {tez}: {A} {len(sa)} satır, {Bk} {len(sb)} satır, ikisinde de {len(ort)}, yalnız {A} {len(sa-sb)}, yalnız {Bk} {len(sb-sa)}')
    if not ort: continue
    lat=[LV.normalized_similarity(la(a[k]['latin']),la(b[k]['latin'])) for k in ort]
    arp=[LV.normalized_similarity(ar(a[k]['arap']),ar(b[k]['arap'])) for k in ort]
    print(f'  aynı metne bağlanan (Latin ≥0.95): {sum(x>=0.95 for x in lat)}, yakın: {sum(0.8<=x<0.95 for x in lat)}, farklı: {sum(x<0.8 for x in lat)}')
    ay=[k for k,x in zip(ort,lat) if x>=0.95]; ap=[LV.normalized_similarity(ar(a[k]['arap']),ar(b[k]['arap'])) for k in ay]
    if ay: print(f'  aynı metne bağlananlarda Arap harfli etiket: birebir aynı {sum(x==1 for x in ap)}/{len(ay)}, ortalama harf benzerliği {sum(ap)/len(ap):.3f}')
    n=0
    for k,x in zip(ort,lat):
        if x<0.8 and n<6: n+=1; print(f'  FARKLI {k}\n     {A}: {a[k]["latin"][:90]}\n     {Bk}: {b[k]["latin"][:90]}')
    n=0
    for k,x in zip(ay,ap):
        if x<1 and n<6: n+=1; print(f'  imla {k} {x:.2f}\n     {A}: {ar(a[k]["arap"])}\n     {Bk}: {ar(b[k]["arap"])}')
    import collections
    print('  güven',A,dict(collections.Counter(a[k].get('guven') for k in sa)),'|',Bk,dict(collections.Counter(b[k].get('guven') for k in sb)))
