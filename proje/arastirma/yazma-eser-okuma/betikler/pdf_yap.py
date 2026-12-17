import json, base64, html, re, sys
sys.path.insert(0,'/home/user/veri/fable')
from birlestir_lib import uyum
D='/home/user/veri/fable'
AD={'talik':('Talik','Gencîne-i Râz (McGill MS Isl. 75)'),'nesih-talik':('Nesih / talik','Defter-i Sukûk (McGill MS Isl. 154)'),
    'nestalik':('Nestalik','Şâmî Mehmed Râgıb Paşa Divanı (McGill MS RBD Turkish 2)'),'rika':("Rik'a","Tensîkât-ı Askeriye (McGill MS Isl. 171)")}
css='''@page{size:A4;margin:14mm 12mm}body{font-family:"Noto Sans",sans-serif;font-size:10.5pt;color:#222}
h1{font-size:17pt;margin:0 0 4px}h2{font-size:13pt;margin:18px 0 6px;border-bottom:1px solid #999;break-after:avoid}
.intro{background:#f4f4f4;padding:8px 10px;border-radius:4px;font-size:9.5pt}
.s{border:1px solid #ccc;border-radius:4px;padding:6px 8px;margin:6px 0;break-inside:avoid}
.s img{max-width:100%;max-height:22mm;display:block;margin:2px 0 4px}
.h{font-size:8.5pt;color:#555}.t{direction:rtl;font-family:"Noto Naskh Arabic",serif;font-size:14pt;line-height:1.5}
.lab{font-size:8.5pt;color:#555;display:inline-block;width:62px}
.row{display:flex;align-items:baseline;gap:6px}.row .t{flex:1}
.chk{font-size:9.5pt;margin-top:4px}.box{display:inline-block;width:10px;height:10px;border:1px solid #333;margin:0 3px 0 10px;vertical-align:middle}
.fix{border-bottom:1px dotted #777;height:20px;margin-top:2px}
.p{display:inline-block;padding:0 6px;border-radius:8px;font-size:8pt;color:#fff}.y{background:#2e7d32}.o{background:#e0a800;color:#222}.d{background:#c62828}'''
cls=lambda v:'y' if v is not None and v>=80 else('o' if v is not None and v>=50 else 'd')
h=[f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>',
'<h1>Osmanlıca yazma satırları: okuma kontrolü</h1>',
'<div class="intro"><b>Rica:</b> Aşağıda dört Osmanlıca yazmadan kesilmiş satırlar var. Her satırın altında iki yapay zekâ okuması bulunuyor: <b>Kraken</b> (yazma okuma motoru) ve <b>Fable 5.2</b> (görüntü okuyan dil modeli). İkisi birbirinden habersiz okudu. '
'Lütfen her satır için hangi okumanın doğru olduğunu işaretleyin. İkisi de yanlışsa satırın doğru metnini "Düzeltme" kısmına Arap harfleriyle yazın. Okuyamadığınız kelimeye [?] koyabilirsiniz.<br>'
'<b>Puanlar:</b> "Fable güveni", Fable\'ın kendi okumasına verdiği puan (0–100). "Uyum", iki okumanın harf harf ne kadar örtüştüğü. Hareke ve yazım farkları sayılmadı.<br>'
'Fable metninde [?] okunamayan, {…} tahmin edilen kelime demek. Yazmalar McGill Üniversitesi Kütüphanesi\'nin archive.org\'daki dijital koleksiyonundan alındı.</div>']
atlanan=0; toplam=0
for k in ['talik','nesih-talik','nestalik','rika']:
    kr={r['id']:r for r in json.load(open(f'{D}/{k}_kraken.json',encoding='utf-8'))}
    fb=json.load(open(f'{D}/{k}_fable.json',encoding='utf-8'))
    h.append(f'<h2>{AD[k][0]}: {AD[k][1]}</h2>')
    for f in fb:
        g=int(f.get('guven') or 0); ft=(f.get('fable') or '').strip()
        if g<10 or not ft: atlanan+=1; continue
        r=kr[f['id']]; u=uyum(r['kraken'],ft); toplam+=1
        import io; from PIL import Image as _I; _b=io.BytesIO(); _I.open(r['resim']).convert('RGB').save(_b,'JPEG',quality=78); img=base64.b64encode(_b.getvalue()).decode()
        h.append(f'<div class="s"><div class="h">Satır {f["id"]} &nbsp; <span class="p {cls(g)}">Fable güveni {g}</span> <span class="p {cls(u)}">Uyum %{u if u is not None else "–"}</span> {html.escape(f.get("not") or "")}</div>'
                 f'<img src="data:image/jpeg;base64,{img}">'
                 f'<div class="row"><span class="lab">Kraken</span><div class="t">{html.escape(r["kraken"])}</div></div>'
                 f'<div class="row"><span class="lab">Fable 5.2</span><div class="t">{html.escape(ft)}</div></div>'
                 f'<div class="chk">Doğru olan:<span class="box"></span>Kraken<span class="box"></span>Fable<span class="box"></span>İkisi de<span class="box"></span>Hiçbiri</div>'
                 f'<div class="row"><span class="lab">Düzeltme</span><div class="fix" style="flex:1"></div></div></div>')
h.insert(3,f'<p class="h">Toplam {toplam} satır. Metin içermeyen {atlanan} küçük parça çıkarıldı.</p>')
h.append('</body></html>')
open('/home/user/veri/pdf/kontrol.html','w',encoding='utf-8').write('\n'.join(h)); print(toplam,atlanan)
