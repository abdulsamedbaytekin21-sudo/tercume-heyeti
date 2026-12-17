"""Çeviri çıktılarının hepsini toplar, denetler ve eğitime hazır veri setini yazar.
Kullanım: python parti_topla.py   → /home/user/veri/tezveri/set/{satir/*.png,*.gt.txt, tum.jsonl, rapor.json}"""
import json,glob,os,re,shutil,unicodedata,collections,sys
sys.path.insert(0,os.path.dirname(__file__)); from ortak import *
from rapidfuzz.distance import Levenshtein as LV
K='/home/user/veri/tezveri'; SET=f'{K}/set'
HAR=re.compile(r'[\u064B-\u0652\u0670\u0640\u0653-\u065F]')
def norm(s):
    s=unicodedata.normalize('NFC',s); s=HAR.sub('',s)
    s=s.replace('ک','ك').replace('ی','ي').replace('ى','ي')   # karşılaştırma için
    return re.sub(r'\s+',' ',s).strip()
def etiket(s):
    s=unicodedata.normalize('NFC',s); s=HAR.sub('',s).replace('ک','ك').replace('ی','ي')
    s=re.sub(r'[^\u0621-\u063A\u0641-\u064A\u0660-\u0669\u067E\u0686\u0698\u06AD\u06AF\u06C0\u06D5 ]','',s)   # yalnız harf, rakam, boşluk
    s=re.sub(r'ي(?=\s|$)','ى',s)            # sonda noktasız ye
    return re.sub(r'\s+',' ',s).strip()
H={}
for t in glob.glob(f'{K}/*/hizali.jsonl'):
    for l in open(t): r=json.loads(l); H[r['ad']]=r
G={}
for f in glob.glob(f'{K}/ceviri/girdi_*.jsonl')+glob.glob(f'{K}/ceviri/deneme_girdi.jsonl'):
    for l in open(f): g=json.loads(l); G[g['ad']]=g['latin']
say=collections.Counter(); out=[]; gor=set()
for f in sorted(glob.glob(f'{K}/ceviri/cikti_*.jsonl')):
    for l in open(f):
        try: c=json.loads(l)
        except Exception: say['bozuk_json']+=1; continue
        r=H.get(c.get('ad'))
        if not r: say['bilinmeyen_ad']+=1; continue
        if r['ad'] in gor: continue
        gor.add(r['ad'])
        if G.get(r['ad'],'').strip()!=r['latin'].strip(): say['hizalama_degisti']+=1; continue
        if r.get('kenar',1)<0.5: say['kenar_uyumsuz']+=1; continue
        a=etiket(c.get('arap',''))
        if not a or len(a)<4: say['bos']+=1; continue
        if c.get('uyum')=='dusuk': say['dusuk_isaretli']+=1; continue
        ks=LV.normalized_similarity(norm(a).replace(' ',''),norm(r['kraken']).replace(' ',''))
        ls=LV.normalized_similarity(isk_ara(a).replace(' ',''),isk_lat(r['latin']).replace(' ',''))
        if ks<0.45: say['kraken_uyumsuz']+=1; continue
        oran=len(norm(a).replace(' ',''))/max(len(norm(r['kraken']).replace(' ','')),1)
        if oran>1.5 or oran<0.6: say['uzunluk_uyumsuz']+=1; continue
        w=r['kutu'][2]-r['kutu'][0]; h=r['kutu'][3]-r['kutu'][1]
        if h<24 or w/max(len(a),1)<3: say['resim_kucuk']+=1; continue
        say['kabul']+=1
        out.append({'ad':r['ad'],'tez':r['tez'],'arap':a,'latin':r['latin'],'kraken_uyum':round(ks,3),'latin_uyum':round(ls,3),'yukseklik':h})
shutil.rmtree(f'{SET}/satir',ignore_errors=True); os.makedirs(f'{SET}/satir',exist_ok=True)
for o in out:
    shutil.copy(f"{K}/{o['tez']}/satir/{o['ad']}.png",f"{SET}/satir/{o['ad']}.png")
    open(f"{SET}/satir/{o['ad']}.gt.txt",'w',encoding='utf-8').write(o['arap'])
with open(f'{SET}/tum.jsonl','w',encoding='utf-8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
tez=collections.Counter(o['tez'] for o in out)
json.dump({'sayilar':say,'tez_basina':tez,'tez_sayisi':len(tez),'ort_kraken_uyum':round(sum(o['kraken_uyum'] for o in out)/max(len(out),1),3)},open(f'{SET}/rapor.json','w'),ensure_ascii=False,indent=1)
print(dict(say)); print('tez sayısı',len(tez),dict(tez))
