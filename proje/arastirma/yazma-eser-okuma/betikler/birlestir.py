"""Kraken ve Fable okumalarını satır satır birleştirip HTML ve CSV üretir."""
import json, base64, html, csv, re, unicodedata, sys, os

HAREKE = re.compile('[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')


def norm(s):
    s = re.sub(r'\[\?\]|[{}]', '', s or '')
    s = unicodedata.normalize('NFC', s)
    s = HAREKE.sub('', s)
    s = re.sub('[إأآٱ]', 'ا', s)
    s = s.replace('ى', 'ي').replace('ی', 'ي').replace('ة', 'ه').replace('ک', 'ك').replace('ؤ', 'و').replace('ئ', 'ي')
    s = re.sub(r'[^\w\s]', '', s)
    return ' '.join(s.split())


def ed(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def uyum(k, f):
    a, b = norm(k), norm(f)
    if not b:
        return None
    return max(0, round(100 * (1 - ed(a, b) / max(len(b), 1))))


ADLAR = {'talik': 'Talik (Gencîne-i Râz)', 'rika': "Rik'a (Tensîkât-ı askeriye)",
         'nestalik': 'Nestalik (Şâmî Râgıb Paşa Divanı)', 'nesih-talik': 'Nesih / talik (Defter-i sukûk)'}
D = '/home/user/veri/fable'
out_html, out_csv = sys.argv[1], sys.argv[2]
rows_all = []
h = ['<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Kraken ve Fable 5.2 okumaları</title><style>'
     'body{font-family:system-ui,sans-serif;max-width:1000px;margin:20px auto;padding:0 12px;color:#222}'
     'h2{margin-top:36px;border-bottom:1px solid #ccc}.s{margin:14px 0;padding:10px;border:1px solid #e3e3e3;border-radius:8px}'
     '.s img{max-width:100%;max-height:90px;display:block;margin-bottom:6px}.l{font-size:12px;color:#666}'
     '.t{direction:rtl;font-size:20px;font-family:"Amiri","Noto Naskh Arabic","Geeza Pro",serif;margin:2px 0 6px}'
     '.b{display:inline-block;padding:2px 8px;border-radius:10px;font-size:12px;margin-right:6px;color:#fff}'
     '.y{background:#2e7d32}.o{background:#f9a825;color:#222}.d{background:#c62828}.note{background:#fff8e1;padding:10px;border-radius:6px}'
     'table.ozet{border-collapse:collapse}table.ozet td,table.ozet th{border:1px solid #ddd;padding:4px 10px;text-align:center}</style></head><body>',
     '<h1>Her satır için Kraken ve Fable 5.2 okumaları</h1>',
     '<p class="note"><b>Nasıl okunur:</b> Her satırın altında önce Kraken\'in (ince ayarsız) okuduğu, sonra Fable 5.2\'nin '
     'birbirinden habersiz okuduğu metin var. <b>Fable güveni:</b> Fable\'ın kendi okumasına verdiği puan (0–100). '
     '<b>Uyum:</b> iki okumanın harf harf ne kadar örtüştüğü (hareke ve elif/yâ farkları sayılmaz). '
     'İki okuma da doğru metin değildir: ikisinin uyuştuğu satırlar büyük ihtimalle doğru okunmuştur, '
     'ayrıştığı satırlara insan gözü gerekir. Fable\'da <code>[?]</code> okunamayan, <code>{...}</code> tahmin edilen kelimedir.</p>']
ozet = []
for k in ['talik', 'rika', 'nestalik', 'nesih-talik']:
    fk = f'{D}/{k}_fable.json'
    if not os.path.exists(fk):
        continue
    kr = {r['id']: r for r in json.load(open(f'{D}/{k}_kraken.json', encoding='utf-8'))}
    fb = json.load(open(fk, encoding='utf-8'))
    h.append(f'<h2>{ADLAR[k]}</h2>')
    us, gs = [], []
    for f in fb:
        r = kr.get(f['id'])
        if not r:
            continue
        u = uyum(r['kraken'], f.get('fable', ''))
        g = int(f.get('guven', 0) or 0)
        gs.append(g)
        if u is not None:
            us.append(u)
        cls = lambda v: 'y' if v is not None and v >= 80 else ('o' if v is not None and v >= 50 else 'd')
        img = base64.b64encode(open(r['resim'], 'rb').read()).decode()
        h.append(f'<div class="s"><img src="data:image/png;base64,{img}">'
                 f'<span class="b {cls(g)}">Fable güveni: {g}</span><span class="b {cls(u)}">Uyum: {u if u is not None else "–"}%</span>'
                 f'<span class="l">{html.escape(f["id"])} {html.escape(f.get("not") or "")}</span>'
                 f'<div class="l">Kraken</div><div class="t">{html.escape(r["kraken"])}</div>'
                 f'<div class="l">Fable 5.2</div><div class="t">{html.escape(f.get("fable", ""))}</div></div>')
        rows_all.append([k, f['id'], r['kraken'], f.get('fable', ''), g, u if u is not None else '', f.get('not', '')])
    ozet.append((ADLAR[k], len(gs), round(sum(gs) / max(len(gs), 1)), round(sum(us) / max(len(us), 1)),
                 sum(1 for g in gs if g >= 80)))
tab = ['<h2>Özet</h2><table class="ozet"><tr><th>Yazma</th><th>Satır</th><th>Ort. Fable güveni</th><th>Ort. uyum</th><th>Güveni ≥80 satır</th></tr>']
tab += [f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}%</td><td>{e}</td></tr>' for a, b, c, d, e in ozet]
tab.append('</table>')
h[3:3] = tab
h.append('</body></html>')
open(out_html, 'w', encoding='utf-8').write('\n'.join(h))
with open(out_csv, 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['yazma', 'satir_id', 'kraken', 'fable', 'fable_guven', 'uyum_yuzde', 'not'])
    w.writerows(rows_all)
for o in ozet:
    print(o)
