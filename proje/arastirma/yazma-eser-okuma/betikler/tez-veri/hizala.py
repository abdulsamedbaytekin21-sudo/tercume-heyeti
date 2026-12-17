"""Tıpkıbasım sayfalarını varaklara, Kraken satırlarını tezdeki satırlara eşler; satır resimlerini keser.
Kullanım: python hizala.py TEZNO
Çıktı: tezveri/TEZNO/hizali.jsonl  (her satır: resim, latin, kraken, benzerlik, varak, satir)  ve  tezveri/TEZNO/satir/*.png"""
import sys,os,json,glob,re
sys.path.insert(0,os.path.dirname(__file__)); from ortak import *
from rapidfuzz.distance import Levenshtein as LV
from PIL import Image
def sim(a,b):
    a=a.replace(' ','');b=b.replace(' ','')
    if not a or not b: return 0.0
    return LV.normalized_similarity(a,b)
def sayfa_sirasi(kok):
    X=sorted(glob.glob(f'{kok}/sayfa/*.xml'))
    def anahtar(p):
        b=os.path.basename(p); m=re.match(r's(\d{4})(\d?)([rlt])',b); return (int(m.group(1)),int(m.group(2) or 0),{'t':0,'r':0,'l':1}[m.group(3)])
    return sorted(X,key=anahtar)
def sayfa_varak_esle(PS,FS,esik=0.32):
    """Tekdüze DP: sayfa i ↔ varak j; atlamaya izin var."""
    n,m=len(PS),len(FS)
    S=[[0.0]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if PS[i] and FS[j]: S[i][j]=sim(PS[i],FS[j])-esik
    D=[[0.0]*(m+1) for _ in range(n+1)]; B=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=[(D[i-1][j],1),(D[i][j-1],2),(D[i-1][j-1]+S[i-1][j-1],3)]
            D[i][j],B[i][j]=max(c)
    i,j=n,m; es={}
    while i>0 and j>0:
        b=B[i][j]
        if b==3:
            if S[i-1][j-1]>0: es[i-1]=j-1
            i-=1;j-=1
        elif b==1: i-=1
        else: j-=1
    return es
def satir_bol(kelimeler,sira_isk,pay=0):
    """Kelimeleri Kraken sıralarına böl (tekdüze DP, iskelet benzerliği). pay: baştan/sondan atlanabilecek kelime sayısı."""
    W=len(kelimeler); R=len(sira_isk)
    KI=[isk_lat(k).replace(' ','') for k in kelimeler]
    uz=[len(s.replace(' ','')) for s in sira_isk]
    ort=max(1,sum(len(k) for k in KI)/max(R,1))
    NEG=-1e9
    D=[[NEG]*(W+1) for _ in range(R+1)]; B=[[0]*(W+1) for _ in range(R+1)]
    for w in range(0,min(pay,W)+1): D[0][w]=0
    for r in range(1,R+1):
        hedef=uz[r-1] or ort
        for w in range(0,W+1):
            en=NEG;arg=w;top='';k=w
            while k>0:
                top=KI[k-1]+top; k-=1
                if len(top)>hedef*2.0+6: break
                if D[r-1][k]==NEG: continue
                sc=D[r-1][k]+(sim(top,sira_isk[r-1])-0.25)*max(len(top),1)
                if sc>en: en=sc;arg=k
            if D[r-1][w]!=NEG and D[r-1][w]>=en: en=D[r-1][w];arg=w   # boş sıra
            D[r][w]=en;B[r][w]=arg
    w=max(range(max(W-pay,0),W+1),key=lambda x:D[R][x])
    out=[]
    for r in range(R,0,-1):
        k=B[r][w]; out.append(' '.join(kelimeler[k:w])); w=k
    return out[::-1]
def akis_esle(ham,akis):
    """Her sayfanın, tez metni akışındaki yerini bul (bulanık arama) → {sayfa_i: (k0,k1)}"""
    from rapidfuzz import fuzz
    KI=[isk_lat(k).replace(' ','') for k in akis]
    tam=''.join(KI); idx=[]
    for i,k in enumerate(KI): idx+= [i]*len(k)
    aday=[]
    for i,h in enumerate(ham):
        R=sira_birlestir(h); ps=''.join(isk_ara(r['metin']).replace(' ','') for r in R)
        if len(ps)<60: continue
        al=fuzz.partial_ratio_alignment(ps,tam)
        if al is None or al.score<50: continue
        aday.append((i,al.dest_start,al.dest_end,al.score))
    # tutarlı (artan) en uzun alt dizi
    n=len(aday); L=[1]*n; P=[-1]*n
    for a in range(n):
        for b in range(a):
            if aday[b][2]<=aday[a][1]+40 and L[b]+1>L[a]: L[a]=L[b]+1;P[a]=b
    if not n: return {}
    a=max(range(n),key=lambda x:L[x]); sec=[]
    while a!=-1: sec.append(aday[a]); a=P[a]
    return {i:(idx[min(d0,len(idx)-1)],idx[min(d1-1,len(idx)-1)]+1,sk) for i,d0,d1,sk in sec}
def kenar(lat,kr):
    """Satırın ilk ve son kelimesi Kraken okumasının başına/sonuna uyuyor mu? (0..1, ikisinin küçüğü)"""
    L=[isk_lat(w).replace(' ','') for w in lat.split()]; L=[x for x in L if x]
    K=isk_ara(kr).replace(' ','')
    if not L or not K: return 0.0
    def uy(parca,hedef): return sim(parca,hedef) if parca and hedef else 0.0
    bas=''.join(L[:2])[:6]; son=''.join(L[-2:])[-6:]
    return round(min(uy(bas,K[:len(bas)]),uy(son,K[-len(son):])),3)
def main():
    tez=sys.argv[1]; kok=f'/home/user/veri/tezveri/{tez}'
    M=json.load(open(f'{kok}/metin.json')); V=M['varaklar']
    X=sayfa_sirasi(kok)
    ham=[kraken_satirlar(x) for x in X]
    numarali=M.get('satir_numarali') and V and not os.environ.get('AKIS')
    if numarali:
        PS=[isk_ara(' '.join(s['metin'] for s in sira_birlestir(h))) for h in ham]
        es=sayfa_varak_esle(PS,[isk_lat(v['metin']) for v in V])
    else: es=akis_esle(ham,M['akis'])
    os.makedirs(f'{kok}/satir',exist_ok=True)
    out=open(f'{kok}/hizali.jsonl','w',encoding='utf-8'); n=0;ns=0;ikinci=0
    for i,x in enumerate(X):
        if i not in es: continue
        ns+=1; sayfa=os.path.basename(x)[:-4]
        if numarali:
            v=V[es[i]]; vad=v['ad']; lat0=v['satirlar'] or []
            R=sira_birlestir(ham[i],beklenen=len(lat0) or None)
        else:
            k0,k1,sk=es[i]; vad=''; R=sira_birlestir(ham[i])
        if not R: continue
        # satır kutuları: blok kenarlarına kadar genişlet; resimleri kes (bir kez)
        im=None; W=H=0
        xs0=sorted(r['x0'] for r in R); xs1=sorted(r['x1'] for r in R)
        X0=xs0[len(xs0)//5]; X1=xs1[-1-len(xs1)//5]
        for k,r in enumerate(R):
            r['ad']=f'{tez}_{sayfa}_{k+1:02d}'; yol=f"{kok}/satir/{r['ad']}.png"
            if im is None: im=Image.open(x[:-4]+'.png').convert('RGB'); W,H=im.size
            h=r['y1']-r['y0']; r['kutu']=(max(min(r['x0'],X0)-10,0),max(r['y0']-int(h*0.08),0),min(max(r['x1'],X1)+10,W),min(r['y1']+int(h*0.08),H))
            if not os.path.exists(yol): im.crop(r['kutu']).save(yol)
            kr2=f"{kok}/satir/{r['ad']}.kr.txt"
            if os.path.exists(kr2):
                t=open(kr2,encoding='utf-8').read().strip()[::-1]
                if len(t)>=len(r['metin'])*0.6: r['metin']=t; ikinci+=1
        if numarali:
            if len(R)!=len(lat0):
                e2=sayfa_varak_esle([isk_ara(r['metin']) for r in R],[isk_lat(l) for l in lat0],esik=0.35)
                cift=[(R[a],lat0[b]) for a,b in sorted(e2.items())]
            else: cift=list(zip(R,lat0))
        else:
            PAY=6; kel=M['akis'][max(k0-PAY,0):k1+PAY]
            lat=satir_bol(kel,[isk_ara(r['metin']) for r in R],pay=2*PAY); cift=[(r,l) for r,l in zip(R,lat) if l.strip()]
        for r,l in cift:
            sm=sim(isk_ara(r['metin']),isk_lat(l))
            out.write(json.dumps({'ad':r['ad'],'tez':tez,'sayfa':sayfa,'varak':vad,'numarali':bool(numarali),'kutu':r['kutu'],'latin':l,'kraken':r['metin'],
                                  'benzerlik':round(sm,3),'kenar':kenar(l,r['metin'])},ensure_ascii=False)+'\n'); n+=1
    out.close()
    print(f'{tez}: {len(X)} sayfa, {ns} eşleşti, {n} satır, ikinci okuma {ikinci}, mod {"A" if numarali else "B"}')
if __name__=='__main__': main()
