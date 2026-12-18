"""Nitelikli bütün tezlerde SAYFA_SAYISI sayfanın satır çerçevelerini (Kraken kesimi) hazırlar. Okuma sonucu kullanılmaz.
Yan yatmış taramalar satır çerçevelerinin biçiminden anlaşılır (satırlar enine değil boyuna uzunsa) ve 270° çevrilip yeniden çıkarılır.
Kullanım: python kesim_tamamla.py [SAYFA_SAYISI=8]"""
import sys,os,json,glob,subprocess,re,shutil,time
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
K='/home/user/veri/tezveri'; PY='/home/user/kraken-env/bin/python'; N=int(sys.argv[1]) if len(sys.argv)>1 else 8
MAN={str(m['tez_no']):m for m in json.load(open('/home/user/veri/tezler/manifest.json'))}
def log(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
def anahtar(p):
    m=re.match(r's(\d{4})(\d?)([rlt])',os.path.basename(p)); return (int(m.group(1)),int(m.group(2) or 0),{'t':0,'r':0,'l':1}[m.group(3)])
def sayfalar(t): return sorted(glob.glob(f'{K}/{t}/sayfa/*.png'),key=anahtar)
def durum(t,**kw):
    f=f'{K}/{t}/durum.json'; d=json.load(open(f)) if os.path.exists(f) else {}
    if kw: d.update(kw); json.dump(d,open(f,'w'),ensure_ascii=False)
    return d
def yatik_mi(t):
    """XML'lerdeki satır çerçevelerinin ortanca en/boy oranı: <1.3 ise sayfa yan yatmış demektir."""
    O=[]
    for x in glob.glob(f'{K}/{t}/sayfa/*.xml'):
        for c in re.findall(r'<TextLine.*?<Coords points="([^"]+)"',open(x,encoding='utf-8').read(),re.S):
            P=[tuple(map(int,p.split(','))) for p in c.split()]; w=max(p[0] for p in P)-min(p[0] for p in P); h=max(p[1] for p in P)-min(p[1] for p in P)
            if h>6 and w>6: O.append(w/h)
    O.sort(); return (len(O)>=20 and O[len(O)//2]<1.3, round(O[len(O)//2],2) if O else None)
def kraken(L,ad):
    L=[p for p in L if not os.path.exists(p[:-4]+'.xml')]
    if not L: return
    q=f'{K}/kuyruk_{ad}.txt'; open(q,'w').write('\n'.join(L)+'\n'); log('kraken',ad,len(L),'sayfa')
    subprocess.run([PY,f'{B}/kraken_toplu.py',q,'4','8'],stdout=open(f'{K}/kuyruk_{ad}.log','w'))
T=[t for t in sorted(MAN) if MAN[t].get('qualified') and sayfalar(t)]
log(len(T),'nitelikli tezde sayfa var')
# 1) her tezde en az 2 sayfa okunmuş olsun (yön denetimi için)
Y=[]
for t in T:
    P=sayfalar(t)
    if len(glob.glob(f'{K}/{t}/sayfa/*.xml'))<2: Y+=[P[int(len(P)*o)] for o in (0.3,0.7)] if len(P)>=4 else P[:2]
kraken(Y,'kesim_yoklama')
# 2) yan yatmışları çevir
for t in T:
    d=durum(t)
    if d.get('don'): continue
    y,o=yatik_mi(t)
    if y:
        pdfs=sorted({anahtar(p)[0] for p in sayfalar(t)})
        shutil.rmtree(f'{K}/{t}/sayfa0',ignore_errors=True); os.rename(f'{K}/{t}/sayfa',f'{K}/{t}/sayfa0')
        for p in pdfs: subprocess.run(['python3',f'{B}/sayfa_cikar.py',t,str(p),str(p),'--don','270'],capture_output=True)
        durum(t,don=270,don_neden=f'satır en/boy {o}'); log('çevrildi',t,o)
# 3) N sayfaya tamamla
D=[]
for t in T:
    P=sayfalar(t); var=[p for p in P if os.path.exists(p[:-4]+'.xml')]
    if len(var)>=N: continue
    kalan=[p for p in P if p not in var]; n=N-len(var)
    if len(kalan)>n: adim=len(kalan)/n; kalan=[kalan[int(i*adim)] for i in range(n)]
    D+=kalan
kraken(D,'kesim_tamamla')
for t in T: durum(t,kesim=len(glob.glob(f'{K}/{t}/sayfa/*.xml')))
log('KESIM_BITTI')
