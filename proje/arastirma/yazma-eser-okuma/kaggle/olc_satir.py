"""Satır resimlerinde okuma doğruluğu (harekesiz, normalize). Kullanım: python olc_satir.py MODEL LISTE.txt [cihaz]
LISTE: her satırda bir .png yolu; yanında aynı adla .gt.txt bulunur. Çıktı: 'DOGRU_HARF <yüzde> SATIR <n>'"""
import sys,os,re,unicodedata,subprocess,tempfile,shutil
HAR=re.compile('[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
def norm(s):
    s=unicodedata.normalize('NFC',s); s=HAR.sub('',s); s=re.sub('[إأآٱ]','ا',s)
    s=s.replace('ى','ي').replace('ی','ي').replace('ک','ك').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    s=re.sub(r'[^\w\s]','',s); return ' '.join(s.split())
def ed(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
model,liste=sys.argv[1:3]; cihaz=sys.argv[3] if len(sys.argv)>3 else 'cpu'
L=[l.strip() for l in open(liste) if l.strip()]
tmp=tempfile.mkdtemp(); a=['kraken','-d',cihaz]
for i,p in enumerate(L): a+=['-i',p,f'{tmp}/{i}.txt']
for k in range(0,len(L),200):       # komut satırı çok uzamasın
    b=['kraken','-d',cihaz]
    for i in range(k,min(k+200,len(L))): b+=['-i',L[i],f'{tmp}/{i}.txt']
    subprocess.run(b+['ocr','-s','-m',model],capture_output=True)
T={'duz':[0,0],'ters':[0,0]}; n=0
for i,p in enumerate(L):
    f=f'{tmp}/{i}.txt'
    if not os.path.exists(f): continue
    g=norm(open(p[:-4]+'.gt.txt',encoding='utf-8').read()); t=open(f,encoding='utf-8').read().strip(); n+=1
    for ad,x in (('duz',t),('ters',t[::-1])):
        T[ad][0]+=ed(norm(x),g); T[ad][1]+=len(g)
shutil.rmtree(tmp,ignore_errors=True)
if not n: print('DOGRU_HARF yok SATIR 0'); sys.exit()
yon=min(T,key=lambda k:T[k][0]); h,u=T[yon]
print(f'DOGRU_HARF {100*(1-h/max(u,1)):.1f} SATIR {n} ({yon})')
