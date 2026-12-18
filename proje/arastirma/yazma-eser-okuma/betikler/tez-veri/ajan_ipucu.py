"""Görev listesine ipucu ekler: aynı tezde daha önce bulunan sayfaların tez metnindeki PDF sayfası (ajan aramayı kısaltsın).
Kullanım: python ajan_ipucu.py GOREV.json"""
import sys,json,glob,os,re
from rapidfuzz import fuzz
K='/home/user/veri/tezveri'
G=json.load(open(sys.argv[1]))
for g in G:
    A=f"{K}/ajan/{g['tez']}"; tm=open(f'{A}/tez_metni.txt',encoding='utf-8').read(); ip=[]
    isaret=[(m.start(),int(m.group(1))) for m in re.finditer(r'=== PDF sayfa (\d+) ===',tm)]
    for f in sorted(glob.glob(f'{A}/cikti_*.jsonl')):
        S=[]
        for l in open(f):
            try: r=json.loads(l)
            except Exception: continue
            if r.get('durum')=='satir' and len(r.get('latin') or '')>=25: S.append(r['latin'])
        if len(S)<5: continue
        al=fuzz.partial_ratio_alignment(S[1],tm)
        if not al or al.score<92: continue
        pg=[n for pos,n in isaret if pos<=al.dest_start]
        if pg: ip.append(f"{os.path.basename(f)[6:-6]} is transcribed on thesis PDF page {pg[-1]}")
    if ip: g['ipucu']='; '.join(ip[:6])
json.dump(G,open(sys.argv[1],'w'),ensure_ascii=False); print(sum(1 for g in G if g.get('ipucu')),'/',len(G),'göreve ipucu eklendi')
