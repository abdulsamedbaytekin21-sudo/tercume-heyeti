import json, sys
sys.path.insert(0,'/home/user/veri/fable')
from birlestir_lib import uyum
from PIL import Image
D='/home/user/veri/fable'; O='/home/user/veri/canli'
AD={'talik':('Talik','Gencîne-i Râz (McGill MS Isl. 75)'),'nesih-talik':('Nesih / talik','Defter-i Sukûk (McGill MS Isl. 154)'),
    'nestalik':('Nestalik','Şâmî Mehmed Râgıb Paşa Divanı (McGill MS RBD Turkish 2)'),'rika':("Rik'a","Tensîkât-ı Askeriye (McGill MS Isl. 171)")}
eserler=[];satir=[]
for k in ['talik','nesih-talik','nestalik','rika']:
    eserler.append({'k':k,'hat':AD[k][0],'eser':AD[k][1]})
    kr={r['id']:r for r in json.load(open(f'{D}/{k}_kraken.json',encoding='utf-8'))}
    for f in json.load(open(f'{D}/{k}_fable.json',encoding='utf-8')):
        g=int(f.get('guven') or 0); ft=(f.get('fable') or '').strip()
        if g<10 or not ft: continue
        r=kr[f['id']]; u=uyum(r['kraken'],ft)
        im=Image.open(r['resim']).convert('RGB')
        if im.width>1400: im=im.resize((1400,round(im.height*1400/im.width)))
        im.save(f'{O}/img/{f["id"]}.jpg','JPEG',quality=80)
        satir.append({'id':f['id'],'k':k,'w':im.width,'h':im.height,'kr':r['kraken'],'fb':ft,'g':g,'u':u,'n':f.get('not') or ''})
json.dump({'eserler':eserler,'satir':satir},open(f'{O}/veri.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(satir))
