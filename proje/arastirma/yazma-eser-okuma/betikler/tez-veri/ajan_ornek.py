"""Denetimden geçen satırlardan göz kontrolü için örnek sayfası üretir (resim | tezdeki okunuş | etiket).
Kullanım: python ajan_ornek.py CIKTI.html ADET [TEZNO ...]   (her tezden ADET satır, eşit aralıklı)"""
import sys,json,base64,html,collections,io
from PIL import Image
K='/home/user/veri/tezveri'; cik=sys.argv[1]; adet=int(sys.argv[2]); ist=set(sys.argv[3:])
D=[json.loads(l) for l in open(f'{K}/ajan/denetim.jsonl')]
G=collections.OrderedDict()
for d in D:
    if d['karar']!='ret' and (not ist or d['tez'] in ist): G.setdefault(d['tez'],[]).append(d)
h='''<html lang="tr"><meta charset="utf-8"><style>body{font-family:DejaVu Sans,sans-serif;margin:20px;width:1500px;color:#222}
h2{font-size:16px;margin:18px 0 6px}table{border-collapse:collapse;width:100%}td{border-bottom:1px solid #ccc;padding:6px;vertical-align:middle}
img{max-width:820px;max-height:120px;display:block}.l{font-size:13px;width:300px}.a{font-size:21px;direction:rtl;text-align:right;width:330px}.k{font-size:11px;color:#666;width:60px}</style><body>'''
for tez,L in G.items():
    adim=max(1,len(L)//adet); sec=L[::adim][:adet]
    h+=f'<h2>Tez {tez} — {len(L)} satırdan {len(sec)} örnek</h2><table>'
    for d in sec:
        im=Image.open(f"{K}/ajan/{tez}/satir/{d['ad']}.png"); o=min(820/im.width,110/im.height,3); im=im.resize((int(im.width*o),int(im.height*o)))
        b=io.BytesIO(); im.save(b,'PNG'); b=base64.b64encode(b.getvalue()).decode()
        h+=f'<tr><td><img src="data:image/png;base64,{b}"></td><td class="l">{html.escape(d["latin"])}</td><td class="a">{html.escape(d["arap"])}</td><td class="k">{d["karar"]}<br>{d["guven"]}<br>{d["ad"].split("_",1)[1]}</td></tr>'
    h+='</table>'
open(cik,'w').write(h+'</body></html>')
