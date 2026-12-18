"""Kaggle'da baştan sona çalışır: eğitimden önce ölç -> eğit -> eğitimden sonra ölç -> sonuç tablosu.
Ortam değişkenleri (deneme için): KOK (veri klasörü), CALISMA (/kaggle/working), CIHAZ (cuda:0), EPOK (25), ALT (0=hepsi)"""
import os,sys,glob,json,subprocess,time,hashlib,re,shutil
CAL=os.environ.get('CALISMA','/kaggle/working'); CIHAZ=os.environ.get('CIHAZ','cuda:0'); EPOK=int(os.environ.get('EPOK','25')); ALT=int(os.environ.get('ALT','0'))
KOK=os.environ.get('KOK') or os.path.dirname(glob.glob('/kaggle/input/**/icerik.json',recursive=True)[0])
B=f'{KOK}/betik'; os.makedirs(f'{CAL}/liste',exist_ok=True)
def yaz(ad,L):
    if ALT: L=L[:ALT]
    open(f'{CAL}/liste/{ad}.txt','w').write('\n'.join(L)+'\n'); return f'{CAL}/liste/{ad}.txt',len(L)
def h(p): return int(hashlib.md5(os.path.basename(p).encode()).hexdigest(),16)
E=sorted(glob.glob(f'{KOK}/egitim/*/*/*.jpg'),key=h)
tr,ntr=yaz('train',[p for p in E if h(p)%12]); va,nva=yaz('val',[p for p in E if h(p)%12==0])
SETLER=[]
for bol in ('sinama','diger'):
    for d in sorted(glob.glob(f'{KOK}/{bol}/*/')):
        s=os.path.basename(d.rstrip('/')); f,n=yaz(f'{bol}_{s}',sorted(glob.glob(d+'*/*.jpg'))); SETLER.append((f'{bol}: {s}',f,n))
AOCP=[] if ALT else sorted(glob.glob(f'{KOK}/aocp/*/'))
print(f'eğitim {ntr} satır, doğrulama {nva} satır, {len(SETLER)} sınama kümesi, {len(AOCP)} kütüphane yazması',flush=True)
def temel_model():
    if os.environ.get('TEMEL'): return os.environ['TEMEL']
    from huggingface_hub import hf_hub_download
    return hf_hub_download('small-models-for-glam/kraken-ppocrv6-medium','medium.safetensors',local_dir=f'{CAL}/temel')
def olc(model):
    S={}
    for ad,f,n in SETLER:
        r=subprocess.run([sys.executable,f'{B}/olc_satir.py',model,f,CIHAZ],capture_output=True,text=True).stdout.strip()
        m=re.search(r'DOGRU_HARF ([\d.]+) SATIR (\d+)',r); S[ad]=(float(m.group(1)),int(m.group(2))) if m else (None,0); print('  ',ad,r,flush=True)
    for d in AOCP:
        r=subprocess.run(['ketos','-d',CIHAZ,'test','-m',model,'-f','alto','-B','8','-u','NFD']+sorted(glob.glob(d+'*.xml')),capture_output=True,text=True)
        m=re.search(r'([\d.]+)%\s+Character Accuracy',(r.stdout+r.stderr).replace('\r','\n')); ad='kütüphane: '+os.path.basename(d.rstrip('/'))
        S[ad]=(float(m.group(1)),0) if m else (None,0); print('  ',ad,S[ad][0],flush=True)
    return S
temel=temel_model(); t0=time.time()
print('\n== EĞİTİMDEN ÖNCE ==',flush=True); once=olc(temel); json.dump(once,open(f'{CAL}/once.json','w'),ensure_ascii=False)
print(f'\n== EĞİTİM == (ölçüm {int(time.time()-t0)} sn sürdü)',flush=True)
cik=f'{CAL}/cikti'; shutil.rmtree(cik,ignore_errors=True)
kom=[sys.executable,f'{B}/ketos_bn_sabit.py','-d',CIHAZ,'--workers','4','train','-i',temel,'--resize','union','-u','NFD','-f','path','-t',tr,'-e',va,
     '-B',os.environ.get('YIGIN','16'),'-N',str(EPOK),'-q','fixed','-r','0.0001','--schedule','cosine','--cos-max',str(EPOK),'--warmup','200','-o',cik]
p=subprocess.Popen(kom,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace',bufsize=1)
gun=open(f'{CAL}/egitim.log','w'); son=''; t1=time.time(); sonyaz=0; tampon=''
while True:
    c=p.stdout.read(400)
    if not c: break
    gun.write(c); tampon+=c; parca=re.split(r'[\r\n]+',tampon); tampon=parca[-1]
    for s in parca[:-1]:
        s=s.strip()
        if not s: continue
        if 'val_accuracy' in s or 'Epoch' in s or '/' in s: son=s
        if 'Error' in s or 'Traceback' in s: print(s,flush=True)
    if time.time()-sonyaz>120 and son:
        print(f'[{int((time.time()-t1)/60)} dk] {son[-150:]}',flush=True); sonyaz=time.time()
p.wait(); gun.close(); print(f'eğitim bitti: {int((time.time()-t1)/60)} dk, çıkış kodu {p.returncode}',flush=True)
iyi=sorted(glob.glob(f'{cik}/best_*.safetensors'))
if not iyi:
    print('EĞİTİLMİŞ MODEL BULUNAMADI. egitim.log dosyasının sonu:'); print(open(f'{CAL}/egitim.log',errors='replace').read()[-3000:]); sys.exit(1)
model=f'{CAL}/osmanlica-nesih-talik.safetensors'; shutil.copy(iyi[-1],model)
for f in glob.glob(f'{cik}/*.ckpt'): os.remove(f)
print('\n== EĞİTİMDEN SONRA ==',flush=True); sonra=olc(model)
L=['Küme | Satır | Önce | Sonra | Fark','---|---|---|---|---']
for ad in once:
    a=once[ad][0]; b=sonra.get(ad,(None,0))[0]
    L.append(f"{ad} | {once[ad][1] or ''} | {a if a is not None else '?'} | {b if b is not None else '?'} | {('%+.1f'%(b-a)) if a is not None and b is not None else '?'}")
L+=['',f'eğitim {ntr} satır, doğrulama {nva} satır; en iyi model: {os.path.basename(iyi[-1])}; toplam süre {int((time.time()-t0)/60)} dk']
open(f'{CAL}/SONUC.md','w',encoding='utf-8').write('\n'.join(L)+'\n'); print('\n== SONUÇ (doğru harf yüzdesi) ==\n'+'\n'.join(L))
