"""Opus ajan çıktılarını denetler (ajanın sözüne güvenmeden, bağımsız ölçütlerle).
  1 biçim      : kayıt eksiksiz mi, etiket kurallara uyuyor mu
  2 iç tutarlık: Latin okunuş ile Arap harfli etiket aynı ünsüz iskeletini veriyor mu
  3 tezde var  : Latin okunuş tez metninde gerçekten geçiyor mu (uydurma/yanlış yer denetimi), sayfa içinde sırası doğru mu
  4 Kraken     : (yalnız işaret) Kraken'in aynı satır için ham okumasıyla benzerlik; Kraken'li eşleştirme varsa aynı satıra mı bağlamış
Kullanım: python ajan_denetle.py [TEZNO ...]   → ajan/denetim.jsonl, ajan/denetim_ozet.json"""
import sys,os,json,glob,re,html,unicodedata,collections
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
from ortak import isk_lat,isk_ara
from rapidfuzz import fuzz
from rapidfuzz.distance import Levenshtein as LV
K='/home/user/veri/tezveri'; AJ=__import__('os').environ.get('AJAN_KOK','ajan')
HAR=re.compile(r'[\u064B-\u0652\u0670\u0640\u0653-\u065F]')
def etiket(s):
    s=unicodedata.normalize('NFC',s); s=HAR.sub('',s).replace('ک','ك').replace('ی','ي')
    s=re.sub(r'[^\u0621-\u063A\u0641-\u064A\u0660-\u0669\u067E\u0686\u0698\u06AD\u06AF\u06C0\u06D5 ]','',s)
    s=re.sub(r'ي(?=\s|$)','ى',s); return re.sub(r'\s+',' ',s).strip()
ARA=re.compile(r'[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]+')
def duz(s): return re.sub(r'\s+',' ',re.sub(r'[^\w\s]|\d',' ',ARA.sub(' ',unicodedata.normalize('NFC',s)).lower())).strip()
def isk_karma(lat):
    """Latin okunuşun iskeleti; tez ayet/hadis gibi yerleri Arap harfiyle vermişse o parçalar Arap iskeletiyle alınır"""
    out=[]; i=0
    for m in ARA.finditer(lat):
        out.append(isk_lat(lat[i:m.start()])); out.append(isk_ara(etiket(m.group()))); i=m.end()
    out.append(isk_lat(lat[i:])); return ''.join(out).replace(' ','')
def knorm(s): return re.sub(r'\s+','',HAR.sub('',s).replace('ک','ك').replace('ی','ي').replace('ى','ي'))
def kraken_metin(xml):
    """çokgen (ilk nokta dizisi) → Kraken ham okuması"""
    t=open(xml,encoding='utf-8').read(); out={}
    for l in re.findall(r'<TextLine.*?</TextLine>',t,re.S):
        c=re.search(r'<Coords points="([^"]+)"',l); u=re.findall(r'<Unicode>(.*?)</Unicode>',l,re.S)
        if c: out[c.group(1).strip()]=html.unescape(u[-1])[::-1] if u else ''
    return out
tezler=sys.argv[1:] or sorted(os.path.basename(d) for d in glob.glob(f'{K}/{AJ}/*') if os.path.isdir(d) and glob.glob(d+'/cikti_*.jsonl'))
TUM=[]; OZ={}
for tez in tezler:
    A=f'{K}/{AJ}/{tez}'; KUTU=json.load(open(f'{A}/kutular.json'))
    tm=duz(re.sub(r'=== PDF sayfa \d+ ===','',open(f'{A}/tez_metni.txt',encoding='utf-8').read()))
    HZ=collections.defaultdict(list)
    if os.path.exists(f'{K}/{tez}/hizali.jsonl'):
        for l in open(f'{K}/{tez}/hizali.jsonl'): d=json.loads(l); HZ[d['sayfa']].append(d)
    say=collections.Counter()
    for f in sorted(glob.glob(f'{A}/cikti_*.jsonl')):
        sayfa=os.path.basename(f)[6:-6]; xml=f'{K}/{tez}/sayfa/{sayfa}.xml'; KM=kraken_metin(xml) if os.path.exists(xml) else {}
        R=[]
        for l in open(f):
            try: R.append(json.loads(l))
            except Exception: say['bozuk_json']+=1
        beklenen=[a for a in KUTU if a.split('_')[1]==sayfa]
        if any(r.get('durum')=='bulunamadi' for r in R): say['sayfa_bulunamadi']+=1; continue
        eksik=set(beklenen)-{r.get('ad') for r in R}
        if eksik: say['eksik_kayit']+=len(eksik)
        # 3 ön hazırlık: sayfanın tezdeki bölgesini bul (satırların tüm metindeki yerlerinin ortancası), sonra o bölgede ara
        def ara(dl,metin):
            if len(dl)<3: return (0,-1)
            al=fuzz.partial_ratio_alignment(dl,metin); sk,pos=(al.score,al.dest_start) if al else (0,-1)
            if sk<85 and len(dl)>30:      # satır tezde sayfa sonuna denk gelmiş olabilir (araya dipnot girer): iki parçayı ayrı ara
                W=dl.split(' ')
                for k in range(2,len(W)-1):
                    p1=' '.join(W[:k]); p2=' '.join(W[k:])
                    if len(p1)<8 or len(p2)<8: continue
                    a1=fuzz.partial_ratio_alignment(p1,metin); a2=fuzz.partial_ratio_alignment(p2,metin)
                    if a1 and a2 and min(a1.score,a2.score)>=92 and 0<=a2.dest_start-a1.dest_start<len(dl)+3000: sk,pos=min(a1.score,a2.score),a1.dest_start; break
            return (sk,pos)
        S=[r for r in R if r.get('durum')=='satir']
        genel=[ara(duz(r.get('latin','') or ''),tm) for r in S]
        iyi=sorted(p for sk,p in genel if sk>=85)
        if iyi:
            m=iyi[len(iyi)//2]; b0=max(m-20000,0); bolge=tm[b0:m+20000]
            yerel=[ara(duz(r.get('latin','') or ''),bolge) for r in S]
        else: yerel=genel
        # sırası doğru olanlar: en uzun artan alt dizi
        ok=[i for i,(sk,p) in enumerate(yerel) if sk>=85]; L=[1]*len(ok); P=[-1]*len(ok)
        for x in range(len(ok)):
            for y in range(x):
                if yerel[ok[y]][1]<=yerel[ok[x]][1] and L[y]+1>L[x]: L[x]=L[y]+1; P[x]=y
        sirali=set()
        if ok:
            x=max(range(len(ok)),key=lambda q:L[q])
            while x!=-1: sirali.add(ok[x]); x=P[x]
        si=-1
        for r in R:
            if r.get('durum')!='satir': say['atla']+=1; continue
            si+=1
            ad=r.get('ad'); k=KUTU.get(ad); neden=[]; bilgi={}
            if not k: say['bilinmeyen_ad']+=1; continue
            kutu=k['kutu'] if isinstance(k,dict) else k
            lat=r.get('latin','') or ''; a=etiket(r.get('arap','') or '')
            if len(a)<3 or len(duz(lat))<3: neden.append('bos')
            # 2 iç tutarlık
            ic=LV.normalized_similarity(isk_karma(lat),isk_ara(a).replace(' ','')) if a and lat else 0
            if ic<0.62: neden.append('ic_tutarsiz')
            # 3 tezde var mı (sayfanın bölgesinde), sırası doğru mu
            sk=yerel[si][0]
            if sk<85: neden.append('tezde_yok' if genel[si][0]<85 else 'baska_yerde')
            elif si not in sirali: neden.append('sira_bozuk')
            # 4 Kraken işaretleri
            ku=None
            if isinstance(k,dict) and KM:
                parca=[(P,KM.get(' '.join(f'{x},{y}' for x,y in P),'')) for P in k['cokgen']]
                kt=' '.join(t for P,t in sorted(parca,key=lambda q:-max(x for x,y in q[0])))
                if len(knorm(kt))>=5: ku=LV.normalized_similarity(knorm(a),knorm(kt))
            hz=None; yc=(kutu[1]+kutu[3])/2
            ad_=[d for d in HZ.get(sayfa,[]) if d['kutu'][1]<=yc<=d['kutu'][3] and min(kutu[2],d['kutu'][2])-max(kutu[0],d['kutu'][0])>=0.7*max(kutu[2]-kutu[0],d['kutu'][2]-d['kutu'][0])]
            if ad_:
                d=min(ad_,key=lambda d:abs((d['kutu'][1]+d['kutu'][3])/2-yc)); hz=round(LV.normalized_similarity(duz(lat),duz(d['latin'])),2)
            w=kutu[2]-kutu[0]; h=kutu[3]-kutu[1]
            if h<18 or w/max(len(a),1)<2.5: neden.append('resim_kucuk')
            g=r.get('guven','')
            karar='ret' if neden else ('supheli' if (g=='dusuk' or ic<0.75 or (hz is not None and hz<0.8) or 'tezde yok' in (r.get('not') or '').lower() and ic<0.85) else 'kabul')
            say[karar]+=1
            for n in neden: say['ret:'+n]+=1
            TUM.append({'ad':ad,'tez':tez,'sayfa':sayfa,'karar':karar,'neden':neden,'guven':g,'latin':lat,'arap':a,'ic':round(ic,2),'tez_puan':round(sk),
                        'kraken_uyum':None if ku is None else round(ku,2),'kraken_hizala':hz,'not':r.get('not',''),'kutu':kutu})
    OZ[tez]=dict(say)
    print(tez,dict(say))
with open(f'{K}/{AJ}/denetim.jsonl','w',encoding='utf-8') as f:
    for t in TUM: f.write(json.dumps(t,ensure_ascii=False)+'\n')
json.dump(OZ,open(f'{K}/{AJ}/denetim_ozet.json','w'),ensure_ascii=False,indent=1)
kab=[t for t in TUM if t['karar']=='kabul']; hz=[t['kraken_hizala'] for t in TUM if t['kraken_hizala'] is not None]
print('TOPLAM',collections.Counter(t['karar'] for t in TUM))
if hz: print(f"Kraken'li eşleştirmeyle karşılaştırılabilen {len(hz)} satır: aynı satır {sum(x>=0.95 for x in hz)}, yakın {sum(0.8<=x<0.95 for x in hz)}, farklı {sum(x<0.8 for x in hz)}")
