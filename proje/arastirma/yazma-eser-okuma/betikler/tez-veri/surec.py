"""Bütün tezler için uçtan uca süreç (kaldığı yerden sürer). Aşamalar:
  A yoklama: her tezden 3 sayfa Kraken'le okunur        B metne uyuyor mu? (uymuyorsa yan yatmış olabilir)
  C yön denemesi: 90°/270° çevrilmiş bir sayfa denenir   D geçen tezlerde 12 sayfaya tamamlanır
  E hizalama: metin ayır → hizala → satırları tek tek okut → yeniden hizala
Kullanım: python surec.py [AZAMI_SAYFA=12]"""
import sys,os,json,glob,subprocess,re,shutil,time
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
from ortak import *
import hizala as HZ
K='/home/user/veri/tezveri'; PY='/home/user/kraken-env/bin/python'
AZAMI=int(sys.argv[1]) if len(sys.argv)>1 else 12
MAN={str(m['tez_no']):m for m in json.load(open('/home/user/veri/tezler/manifest.json'))}
def log(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
def anahtar(p):
    m=re.match(r's(\d{4})(\d?)([rlt])',os.path.basename(p)); return (int(m.group(1)),int(m.group(2) or 0),{'t':0,'r':0,'l':1}[m.group(3)])
def sayfalar(t,kl='sayfa'): return sorted(glob.glob(f'{K}/{t}/{kl}/*.png'),key=anahtar)
def durum(t,**kw):
    f=f'{K}/{t}/durum.json'; d=json.load(open(f)) if os.path.exists(f) else {}
    if kw: d.update(kw); json.dump(d,open(f,'w'),ensure_ascii=False)
    return d
def kraken(L,ad):
    L=[p for p in L if not os.path.exists(p[:-4]+'.xml')]
    if not L: return
    q=f'{K}/kuyruk_{ad}.txt'; open(q,'w').write('\n'.join(L)+'\n'); log('kraken',ad,len(L),'sayfa')
    subprocess.run([PY,f'{B}/kraken_toplu.py',q,'4','8'],stdout=open(f'{K}/kuyruk_{ad}.log','w'))
def metin(t):
    if not os.path.exists(f'{K}/{t}/metin.json'):
        subprocess.run(['python3',f'{B}/metin_ayir.py',t],capture_output=True,timeout=900)
    try: return json.load(open(f'{K}/{t}/metin.json'))
    except Exception: return None
def puan(t,xmls):
    """(metinde yeri bulunan sayfa sayısı, en iyi puan)"""
    M=metin(t)
    if not M or len(M.get('akis',[]))<500: return (0,0)
    ham=[kraken_satirlar(x) for x in xmls if os.path.exists(x)]
    try: es=HZ.akis_esle(ham,M['akis'])
    except Exception as e: return (0,0)
    return (len(es),max([v[2] for v in es.values()],default=0))
T=sorted(t for t in os.listdir(K) if t.isdigit() and sayfalar(t))
log(len(T),'tezde sayfa var')
# A yoklama
Y={}
for t in T:
    if durum(t).get('asama'): continue
    if t in MAN and not MAN[t].get('qualified'): durum(t,asama='kaldi',neden='nitelikli değil'); continue
    P=sayfalar(t); var=[p for p in P if os.path.exists(p[:-4]+'.xml')]
    Y[t]=var[:6] if len(var)>=3 else [P[int(len(P)*o)] for o in (0.2,0.5,0.8)] if len(P)>=3 else P
kraken(sorted({p for L in Y.values() for p in L}),'yoklama')
# B
for t,L in Y.items():
    n,s=puan(t,[p[:-4]+'.xml' for p in L])
    ok=n>=2 or (n>=1 and s>=65)
    durum(t,asama='gecti' if ok else 'yon_dene',yoklama=[n,round(s,1)],don=0); log('yoklama',t,n,round(s,1),'geçti' if ok else '—')
# C yön denemesi (yalnız yan yatmış olabilecekler)
C={}
for t in T:
    d=durum(t)
    if d.get('asama')!='yon_dene': continue
    m=MAN.get(t,{}); tk=json.load(open(f'{K}/{t}/tipki.json'))
    w,h=(tk.get('ornek_boyut') or [[0,0]])[0]
    if not m.get('qualified'): durum(t,asama='kaldi',neden='metne uymadı'); continue
    S=[p for r in tk['araliklar'] for p in range(r[0],r[1]+1)]; p=S[len(S)//2]
    for don in (90,270):
        subprocess.run(['python3',f'{B}/sayfa_cikar.py',t,str(p),str(p),'--don',str(don),'--hedef',f'yon{don}'],capture_output=True)
    C[t]=p
kraken(sorted(p for t in C for don in (90,270) for p in sayfalar(t,f'yon{don}')),'yon')
for t in C:
    R={don:puan(t,[p[:-4]+'.xml' for p in sayfalar(t,f'yon{don}')]) for don in (90,270)}
    don=max(R,key=lambda k:(R[k][0],R[k][1]))
    if R[don][0]>=1 and R[don][1]>=55:
        pdfs=sorted({anahtar(p)[0] for p in sayfalar(t)})
        shutil.rmtree(f'{K}/{t}/sayfa0',ignore_errors=True); os.rename(f'{K}/{t}/sayfa',f'{K}/{t}/sayfa0')
        for p in pdfs: subprocess.run(['python3',f'{B}/sayfa_cikar.py',t,str(p),str(p),'--don',str(don)],capture_output=True)
        durum(t,asama='gecti',don=don,yon=[list(R[90]),list(R[270])]); log('yön',t,don,R)
    else: durum(t,asama='kaldi',neden='yön denemesi de uymadı',yon=[list(R[90]),list(R[270])]); log('yön',t,'—',R)
# D tamamla
D=[]
for t in T:
    if durum(t).get('asama')!='gecti': continue
    P=sayfalar(t); var=[p for p in P if os.path.exists(p[:-4]+'.xml')]
    if len(var)>=AZAMI: continue
    kalan=[p for p in P if p not in var]; n=AZAMI-len(var)
    if len(kalan)>n: adim=len(kalan)/n; kalan=[kalan[int(i*adim)] for i in range(n)]
    D+=kalan
kraken(D,'tamamla')
# E hizala
import tez_isle
for t in T:
    d=durum(t)
    if d.get('asama')!='gecti': continue
    try:
        subprocess.run([PY,f'{B}/tez_isle.py','hizala',t],capture_output=True,timeout=3600)
        R=[json.loads(l) for l in open(f'{K}/{t}/hizali.jsonl')]
        iyi=[r for r in R if r['benzerlik']>=(0.5 if r['numarali'] else 0.58) and r.get('kenar',0)>=0.5]
        durum(t,asama='hizalandi',satir=len(R),iyi=len(iyi),mod='A' if R and R[0]['numarali'] else 'B'); log('hizala',t,len(R),'satır,',len(iyi),'iyi')
    except Exception as e: durum(t,asama='kaldi',neden='hizalama hatası: '+str(e)[:80]); log('hizala',t,'HATA',str(e)[:80])
log('SUREC_BITTI')
