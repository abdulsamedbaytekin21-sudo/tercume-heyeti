"""Hizalanmış satırlardan çeviri partileri üretir.
Kullanım: python parti_yap.py PARTI_ADI AZAMI_SATIR_TEZ TEZNO [TEZNO...]   → ceviri/girdi_{PARTI_ADI}_{n}.jsonl (≤420 satır)"""
import sys,json,os,collections
ad=sys.argv[1]; azami=int(sys.argv[2]); tezler=sys.argv[3:]
os.makedirs('/home/user/veri/tezveri/ceviri',exist_ok=True)
sec=[]
for t in tezler:
    p=f'/home/user/veri/tezveri/{t}/hizali.jsonl'
    if not os.path.exists(p): continue
    R=[json.loads(l) for l in open(p)]
    S=collections.OrderedDict()
    for r in R: S.setdefault(r['sayfa'],[]).append(r)
    # iyi sayfalar: satırların çoğu eşleşmiş
    iyi=[]
    for s,L in S.items():
        ok=[r for r in L if r['benzerlik']>=(0.5 if r['numarali'] else 0.58) and r.get('kenar',1)>=0.5 and len(r['latin'])>=6 and (r['kutu'][3]-r['kutu'][1])>=24 and len(r['latin'])<=160]
        if len(ok)>=max(3,len(L)*0.6): iyi.append(ok)
    if not iyi: continue
    top=sum(len(x) for x in iyi)
    if top>azami:   # eşit aralıklı sayfa seç
        ort=top/len(iyi); n=max(1,int(azami/ort)); adim=len(iyi)/n; iyi=[iyi[int(i*adim)] for i in range(n)]
    for L in iyi: sec+=L
    print(t,'seçilen satır',sum(len(x) for x in iyi),'/',len(R))
# partilere böl (sayfa bütünlüğünü koru)
P=[[]]
for i,r in enumerate(sec):
    if len(P[-1])>=400 and (i==0 or r['sayfa']!=sec[i-1]['sayfa'] or r['tez']!=sec[i-1]['tez']): P.append([])
    P[-1].append(r)
for n,L in enumerate(P):
    with open(f'/home/user/veri/tezveri/ceviri/girdi_{ad}_{n:02d}.jsonl','w',encoding='utf-8') as f:
        for r in L: f.write(json.dumps({'ad':r['ad'],'sayfa':r['tez']+'_'+r['sayfa'],'numarali':r['numarali'],'latin':r['latin'],'kraken':r['kraken']},ensure_ascii=False)+'\n')
    print('parti',n,len(L))
