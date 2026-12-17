"""Ortak yardımcılar: eski çeviriyazı fontu düzeltme, iskelet (ünsüz sınıfı) çıkarma, Kraken XML okuma."""
import re,html,unicodedata
ESKI={'À':'ā','Á':'Ā','í':'ī','Í':'Ī','ÿ':'ū','Ÿ':'Ū','è':'ʿ','é':'ʾ','ó':'ḥ','Ó':'Ḥ','ò':'ḫ','Ò':'Ḫ','ã':'ṣ','Ã':'Ṣ','ù':'ṭ','Ù':'Ṭ',
 'ú':'ḳ','Ú':'Ḳ','à':'ġ','á':'Ġ','õ':'ẕ','Õ':'Ẕ','ô':'ẓ','Ô':'Ẓ','ø':'ż','Ø':'Ż','å':'s̱','Å':'S̱','ë':'ė','ì':'ı'}
def eski_font_mu(t):
    n=sum(t.count(c) for c in 'ÀóúãùàòõôøåèÿíÁÓÚ'); return n>len(t)*0.004
def duzelt(t): return ''.join(ESKI.get(c,c) for c in t)
# --- iskelet: Latin çeviriyazı ve Arap harfli metni aynı kaba ünsüz sınıflarına indir ---
LAT={'b':'B','p':'B','t':'T','ṭ':'T','c':'C','ç':'C','d':'D','ḍ':'D','r':'R','z':'Z','ẕ':'Z','ż':'Z','ẓ':'Z','j':'Z','s':'S','ş':'S','ṣ':'S',
 'f':'F','k':'K','ḳ':'K','g':'K','ġ':'K','ğ':'K','ñ':'K','q':'K','l':'L','m':'M','n':'N','h':'H','ḥ':'H','ḫ':'H','x':'H'}
ARA={'ب':'B','پ':'B','ت':'T','ط':'T','ة':'T','ث':'S','ج':'C','چ':'C','ح':'H','خ':'H','ه':'H','د':'D','ذ':'Z','ر':'R','ز':'Z','ژ':'Z','س':'S','ش':'S','ص':'S','ض':'Z','ظ':'Z',
 'غ':'K','ف':'F','ق':'K','ك':'K','ک':'K','گ':'K','ڭ':'K','ل':'L','م':'M','ن':'N'}
def isk_lat(s):
    s=unicodedata.normalize('NFC',s.lower().replace('s̱','s').replace('i̇','i'))
    out=[]
    for w in re.split(r'[\s\-]+',s):
        k=''.join(LAT.get(c,'') for c in w)
        if w[:1]=='v': k='V'+k          # baştaki vav (ve, var, vaḳt)
        out.append(k)
    return ' '.join(x for x in out if x)
def isk_ara(s):
    out=[]
    for w in s.split():
        w=re.sub(r'ه$','',w)          # sondaki he çoğu kez ünlü
        k=''.join(ARA.get(c,'') for c in w)
        if w[:1]=='و' and len(w)>1 or w=='و': k='V'+k
        out.append(k)
    return ' '.join(x for x in out if x)
def benzerlik(a,b):
    """0..1; Levenshtein tabanlı (boşluksuz)."""
    a=a.replace(' ','');b=b.replace(' ','')
    if not a and not b: return 1.0
    if not a or not b: return 0.0
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        q=[i]
        for j,cb in enumerate(b,1): q.append(min(p[j]+1,q[j-1]+1,p[j-1]+(ca!=cb)))
        p=q
    return 1-p[-1]/max(len(a),len(b))
def kraken_satirlar(xml):
    t=open(xml,encoding='utf-8').read(); out=[]
    for l in re.findall(r'<TextLine.*?</TextLine>',t,re.S):
        c=re.search(r'<Coords points="([^"]+)"',l)
        if not c: continue
        P=[tuple(map(int,p.split(','))) for p in c.group(1).split()]
        xs=[p[0] for p in P]; ys=[p[1] for p in P]
        u=re.findall(r'<Unicode>(.*?)</Unicode>',l,re.S); u=html.unescape(u[-1])[::-1] if u else ''
        out.append({'x0':min(xs),'x1':max(xs),'y0':min(ys),'y1':max(ys),'metin':u})
    return out
def sira_birlestir(L,beklenen=None):
    """Kraken parçalarını satır sıralarına topla: hareke sıralarını ele, aynı satırın parçalarını birleştir."""
    L=[l for l in L if l['x1']-l['x0']>8]
    if not L: return []
    harf=lambda l: len(re.sub(r'[^\u0621-\u064A\u066E-\u06D3]','',l['metin']))
    ana=[l for l in L if harf(l)>=4]
    if not ana: return []
    H=sorted(l['y1']-l['y0'] for l in ana)[len(ana)//2]
    ana=[l for l in ana if (l['y1']-l['y0'])>=0.55*H]
    ana.sort(key=lambda l:(l['y0']+l['y1'])/2)
    sira=[]
    for l in ana:
        yc=(l['y0']+l['y1'])/2
        if sira and abs(yc-sira[-1]['yc'])<0.45*H: sira[-1]['p'].append(l); sira[-1]['yc']=sum((p['y0']+p['y1'])/2 for p in sira[-1]['p'])/len(sira[-1]['p'])
        else: sira.append({'yc':yc,'p':[l]})
    out=[]
    for s in sira:
        p=sorted(s['p'],key=lambda l:-l['x1'])       # sağdan sola
        out.append({'x0':min(q['x0'] for q in p),'x1':max(q['x1'] for q in p),'y0':min(q['y0'] for q in p),'y1':max(q['y1'] for q in p),
                    'metin':' '.join(q['metin'] for q in p)})
    W=max(o['x1']-o['x0'] for o in out)
    if beklenen and len(out)>beklenen:   # en dar olanları at
        out=sorted(sorted(out,key=lambda o:-(o['x1']-o['x0']))[:beklenen],key=lambda o:o['y0'])
    return out
