"""Nesih + talik denemesi için Kaggle veri paketini kurar (token harcamaz).
Çıktı: /home/user/veri/kaggle/osmanlica/{egitim,sinama,diger,aocp,betik} ve osmanlica.zip"""
import os,sys,csv,shutil,collections,hashlib,glob,json,warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from duzelt import duzelt
from PIL import Image
K='/home/user/veri'; P=f'{K}/tezveri/paket'; O=f'{K}/kaggle/osmanlica'
AD={'nesih (harekesiz/küçük)':'nesih','harekeli nesih':'harekeli_nesih','talik':'talik','nestalik':'nestalik',"rik'a":'rika','divanî':'divani','şikeste':'sikeste'}
EGIT={'nesih','harekeli_nesih','talik'}
R=[r for r in csv.DictReader(open(f'{P}/satirlar.csv',encoding='utf-8')) if r['karar']=='kabul' and r['hat'] in AD]
say=collections.Counter(r['tez'] for r in R); hat={r['tez']:AD[r['hat']] for r in R}
sinama=set()
for s in sorted(EGIT):
    T=sorted([t for t in say if hat[t]==s and 25<=say[t]<=130],key=lambda t:(t not in ('264985','578773','469764'),hashlib.md5(t.encode()).hexdigest()))
    n=0
    for t in T:
        if n>=140: break
        sinama.add(t); n+=say[t]
shutil.rmtree(O,ignore_errors=True); oz=collections.defaultdict(collections.Counter)
for r in R:
    s=AD[r['hat']]; t=r['tez']
    bol='egitim' if (s in EGIT and t not in sinama) else ('sinama' if s in EGIT else 'diger')
    d=f'{O}/{bol}/{s}/{t}'; os.makedirs(d,exist_ok=True)
    im,aci=duzelt(Image.open(f"{P}/kabul/{t}/{r['ad']}.png")); im.convert('RGB').save(f"{d}/{r['ad']}.jpg",quality=93); shutil.copy(f"{P}/kabul/{t}/{r['ad']}.gt.txt",d)
    if aci: oz['duzeltilen'][s]+=1
    oz[bol][s]+=1; oz[bol+'_tez'][s+':'+t]+=1
for d in glob.glob(f'{K}/aocp/*/'):
    shutil.copytree(d,f'{O}/aocp/{os.path.basename(d.rstrip("/"))}')
Image.MAX_IMAGE_PIXELS=None
import re
for x in glob.glob(f'{O}/aocp/*/*.xml'):           # sayfa resimlerini küçült (PNG -> JPEG), ALTO içindeki adları da değiştir
    m=open(x,encoding='utf-8').read(); dd=os.path.dirname(x)
    for png in set(re.findall(r'[^<>"/]+\.png',m)):
        if os.path.exists(f'{dd}/{png}'): Image.open(f'{dd}/{png}').convert('RGB').save(f'{dd}/{png[:-4]}.jpg',quality=90); os.remove(f'{dd}/{png}')
        m=m.replace(png,png[:-4]+'.jpg')
    open(x,'w',encoding='utf-8').write(m)
os.makedirs(f'{O}/betik'); 
for f in glob.glob(f'{K}/kaggle/osm/*.py'): shutil.copy(f,f'{O}/betik')
rap={b:dict(oz[b]) for b in ('egitim','sinama','diger')}; rap['sinama_tezleri']=sorted(sinama); rap['egik_duzeltilen']=dict(oz['duzeltilen'])
rap['hattat']={b:len({k for k in oz[b+'_tez']}) for b in ('egitim','sinama','diger')}
json.dump(rap,open(f'{O}/icerik.json','w'),ensure_ascii=False,indent=1); print(json.dumps(rap,ensure_ascii=False))
