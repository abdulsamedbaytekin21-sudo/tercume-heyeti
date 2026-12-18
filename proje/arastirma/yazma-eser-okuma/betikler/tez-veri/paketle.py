"""Denetimden geçen satırları eğitime hazır pakete çevirir (token harcamaz).
Çıktı: paket/kabul/{TEZ}/{ad}.png + {ad}.gt.txt (Arap harfli etiket), paket/supheli/... (ayrı), paket/satirlar.csv, paket/OZET.md
Eğitim/sınama ayrımı yazma (tez) bazında: bir hattatın satırları ya hep eğitimde ya hep sınamada."""
import os,json,csv,shutil,collections,hashlib,re,unicodedata
K='/home/user/veri/tezveri'; P=f'{K}/paket'
HAR=re.compile(r'[\u064B-\u0652\u0670\u0640\u0653-\u065F]')
def etiket(s):
    s=unicodedata.normalize('NFC',s); s=HAR.sub('',s).replace('ک','ك').replace('ی','ي')
    s=re.sub(r'[^\u0621-\u063A\u0641-\u064A\u0660-\u0669\u067E\u0686\u0698\u06AD\u06AF\u06C0\u06D5 ]','',s)
    s=re.sub(r'ي(?=\s|$)','ى',s); return re.sub(r'\s+',' ',s).strip()
MAN={str(m['tez_no']):m for m in json.load(open('/home/user/veri/tezler/manifest.json'))}
D=[json.loads(l) for l in open(f'{K}/ajan/denetim.jsonl')]
shutil.rmtree(P,ignore_errors=True)
say=collections.defaultdict(collections.Counter); rows=[]
for d in D:
    if d['karar'] not in ('kabul','supheli'): continue
    t=d['tez']; src=f"{K}/ajan/{t}/satir/{d['ad']}.png"
    if not os.path.exists(src): say[t]['resim_yok']+=1; continue
    a=etiket(d['arap'])
    if len(a)<3: continue
    hedef=f"{P}/{d['karar']}/{t}"; os.makedirs(hedef,exist_ok=True)
    shutil.copy(src,f"{hedef}/{d['ad']}.png"); open(f"{hedef}/{d['ad']}.gt.txt",'w',encoding='utf-8').write(a+'\n')
    say[t][d['karar']]+=1; m=MAN.get(t,{})
    rows.append({'ad':d['ad'],'tez':t,'sayfa':d['sayfa'],'karar':d['karar'],'guven':d.get('guven',''),'hat':m.get('hat_class',''),'dil':m.get('language',''),'yuzyil':m.get('century',''),'arap':a,'latin':d.get('latin','')})
# eğitim / sınama: tez bazında; her hat türünden yaklaşık her 8 tezden biri sınamaya (kararlı: tez no özetine göre)
hatli=collections.defaultdict(list)
for t in say:
    if say[t]['kabul']>=20: hatli[MAN.get(t,{}).get('hat_class','?')].append(t)
sinama=set()
for h,T in hatli.items():
    T.sort(key=lambda t:hashlib.md5(t.encode()).hexdigest())
    sinama|=set(T[:max(1,len(T)//8)]) if len(T)>=3 else set()
for r in rows: r['bolum']='sinama' if r['tez'] in sinama else 'egitim'
with open(f'{P}/satirlar.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['ad','tez','sayfa','karar','guven','bolum','hat','dil','yuzyil','arap','latin']); w.writeheader(); w.writerows(rows)
for b in ('egitim','sinama'):
    open(f'{P}/{b}.txt','w').write('\n'.join(f"kabul/{r['tez']}/{r['ad']}.png" for r in rows if r['karar']=='kabul' and r['bolum']==b)+'\n')
hat=collections.Counter(); hatT=collections.defaultdict(set)
for r in rows:
    if r['karar']=='kabul': hat[r['hat']]+=1; hatT[r['hat']].add(r['tez'])
kab=sum(1 for r in rows if r['karar']=='kabul'); sup=len(rows)-kab
L=[f'# Tezlerden derlenen satır seti','',f'- Kabul edilen satır: **{kab}** ({len([t for t in say if say[t]["kabul"]])} yazma / hattat)',f'- Şüpheli (ayrı klasörde, eğitime katılmıyor): {sup}',
   f'- Sınamaya ayrılan yazmalar ({len(sinama)}): {", ".join(sorted(sinama))}','','## Hat türüne göre (kabul)','','| Hat | Satır | Yazma |','|---|---|---|']
for h,n in hat.most_common(): L.append(f'| {h or "?"} | {n} | {len(hatT[h])} |')
L+=['','## Yazma başına','','| Tez no | Hat | Kabul | Şüpheli |','|---|---|---|---|']
for t in sorted(say,key=lambda t:-say[t]['kabul']): L.append(f"| {t} | {MAN.get(t,{}).get('hat_class','')} | {say[t]['kabul']} | {say[t]['supheli']} |")
open(f'{P}/OZET.md','w',encoding='utf-8').write('\n'.join(L)+'\n'); print('\n'.join(L[:16]))
