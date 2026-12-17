#!/usr/bin/env python3
"""Qualify one thesis PDF: text layer, facsimile ranges, folio markers, hat. Writes JSON to stdout."""
import sys, re, json, subprocess, statistics, collections, os

def run(cmd, timeout=900):
    return subprocess.run(cmd, capture_output=True, timeout=timeout).stdout.decode('utf-8', 'replace')

TRANSLIT = set('âîûÂÎÛḥṣżṭẕḫġñāīūēōḤṢŻṬẔḪĠÑĀĪŪʿʾ‘’ŋḳḲṯṮẓẒḍḌẖḏǧçČčšŞ')
SPECIAL = set('ḥṣżṭẕḫġāīūḤṢŻṬẔḪĠĀĪŪʿʾḳḲṯẓḍŋẖ')
ARABIC = re.compile(r'[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]')

_Q = "['’ʿ‘`´ʻ]?"
_TERM = (r"(?:[Nn]esta" + _Q + r"l[iîī]k|[Tt]a" + _Q + r"l[iîī]k|[Nn]es[iī][hḫ]|[Nn]esh[iî]|[Rr][iıī]k" + _Q + r"[aâ]|[Dd][iîī]v[aâā]n[iîī]|"
         r"[Ss]iy[aâā]k[aâā]t|[Ss]ülüs|[Şş]ikeste|[Mm]uhakkak|[Rr]eyh[aâ]n[iî]|[Mm]ağrib[iî]|[Kk][ûu]f[iî]|"
         r"NESİH|TALİK|TA'LİK|NESTALİK|RİK'A|RIK'A|DİVANÎ|DİVANİ|SİYAKAT|SÜLÜS)")
HAT_PAT = re.compile(
    r"((?:[Hh]arekeli|[Hh]areketli|[Hh]arekesiz|[Oo]kunaklı|[Kk]ırık|[Kk]ırma|[Cc]el[iî]|[İi]nce|[Gg]üzel|[Dd]üzgün|[İi]şlek|[Aa]cemi)\s+)?"
    r"(?<![\w-])(" + _TERM + r")(?![\w])")
# tight context: the term must be directly tied to hat / yazı
HAT_AFTER = re.compile(r"^\W{0,3}\s*(?:bir\s+)?(?:hat\b|hatt|hat[ıi]|yazı|kırması|ile\s+(?:yaz|istinsah|kaleme)|\(?harekeli|ile\b|tarzı|türü|nevi|kalem)", re.I)
HAT_BEFORE = re.compile(r"(?:hatt?[ıi]?|hat\s*türü|yazı\s*(?:türü|çeşidi|şekli|stili|tipi)?(?:sı|su)?|yazısı|hattı|hattıyla|kalemi)\s*[:;,\-–]?\s*(?:olarak\s+|ise\s+|da\s+|de\s+)?(?:harekeli\s+|harekesiz\s+|okunaklı\s+|güzel\s+|bir\s+)*$", re.I)

def norm_hat(s):
    s = s.lower()
    s = re.sub(r"['’ʿ‘`´ʻ]", "", s)
    s = s.replace('î', 'i').replace('ī', 'i').replace('â', 'a').replace('ā', 'a').replace('ḫ', 'h').replace('ı', 'i')
    if s.startswith('nestal'): return 'nestalik'
    if s.startswith('tal'): return 'talik'
    if s.startswith('nes'): return 'nesih'
    if s.startswith('rik'): return 'rika'
    if s.startswith('div'): return 'divani'
    if s.startswith('siy'): return 'siyakat'
    if 'sülüs' in s or 'lüs' in s: return 'sülüs'
    return s

MARKERS = [
    # (name, regex, kind)  kind: 'folio' (12a/12b), 'page' (sayfa no), 'item' (hüküm/belge/şiir no)
    ('[12a]',   re.compile(r'\[\s*(?:[Vv](?:r|k|arak)?\.?\s*)?(\d{1,3})\s*[-/]?\s*([abAB])\s*\]'), 'folio'),
    ('(12a)',   re.compile(r'\(\s*(?:[Vv](?:r|k|arak)?\.?\s*)?(\d{1,3})\s*[-/]?\s*([abAB])\s*\)'), 'folio'),
    ('{12a}',   re.compile(r'\{\s*(\d{1,3})\s*[-/]?\s*([abAB])\s*\}'), 'folio'),
    ('12ᵃ',     re.compile(r'(?<!\d)(\d{1,3})\s*([ᵃᵇ])'), 'folio'),
    ('Varak 12a / vr. 12a', re.compile(r'(?:[Vv]arak|VARAK|[Vv]r\.|[Vv]k\.|[Yy]k\.)\s*[:.]?\s*(\d{1,3})\s*[-/]?\s*([abAB])(?![\w])'), 'folio'),
    ('12a (satır başı / tek başına)', re.compile(r'(?m)^[ \t]*(\d{1,3})\s*[-/]?\s*([ab])[ \t]*[.)\]:]?[ \t]*$'), 'folio'),
    ('/12a/ , |12a| , <12a> , -12a-', re.compile(r'[/|<«\-–]\s*(\d{1,3})\s*([abAB])\s*[/|>»\-–]'), 'folio'),
    ('[12r]/[12v]', re.compile(r'[\[(]\s*(\d{1,3})\s*([rv])\s*[\])]'), 'folio'),
    ('12a/1 (varak/satır)', re.compile(r'(?<![\w/])(\d{1,3})\s*([ab])\s*[/\-]\s*0?1(?!\d)'), 'folio'),
    ('[s. 12] / [S. 12] / [Sayfa 12]', re.compile(r'[\[(]\s*(?:[Ss](?:ayfa|ahife)?|SAYFA|[Ss]h?|[Ss]yf)\s*[.:]?\s*(?:[Nn]o\s*[.:]?\s*)?(\d{1,3})()\s*[\])]'), 'page'),
    ('Sayfa: 12 / Sahife No: 12', re.compile(r'(?m)^[ \t]*[-–]?\s*(?:Sayfa|Sahife|SAYFA|SAHİFE|Sahîfe|Syf|S)\s*[.:/]?\s*(?:[Nn]o|NO|Nu|Numarası)?\s*[.:\-]?\s*(\d{1,3})()\s*[-–]?[ \t]*$'), 'page'),
    ('s. 12-H.K. 3 (sayfa-hüküm)', re.compile(r'(?m)^[ \t]*[sS]\.\s*(\d{1,3})()\s*[-–/]\s*(?:H\.?\s?K\.?|[Hh]\.|[Bb]\.|[Nn]o\.?)\s*\d+'), 'page'),
    ('12/3 (sayfa/hüküm no, satır başı)', re.compile(r'(?m)^[ \t]*(?:[A-ZÇĞİÖŞÜ]{1,5}\.?\s*)?(\d{1,3})()\s*/\s*\d{1,4}[ \t]*[-–.)]?[ \t]*$'), 'page'),
    ('[12]', re.compile(r'\[\s*(\d{1,3})()\s*\]'), 'page'),
    ('Hüküm No: 12 / Belge No: 12', re.compile(r'(?m)^[ \t]*(?:Hüküm|HÜKÜM|Belge|BELGE|Hüccet|Kayıt|KAYIT|Sıra|Vesika|Mektup|MEKTUP|Numero|NUMERO|Hüccet No|Hüküm no|Belge no)\s*(?:[Nn]o|NO|Nu|Numarası|Sayısı)?\s*[.:\-]?\s*(\d{1,4})()\b'), 'item'),
    ('12a (metin içi)', re.compile(r'(?<![\w/\-.])(\d{1,3})([ab])(?![\w/\-])'), 'folio'),
]

def analyse(pdf):
    res = {'pdf_path': pdf}
    info = run(['pdfinfo', pdf])
    m = re.search(r'Pages:\s+(\d+)', info)
    if not m:
        res.update(qualified=False, reject_reason='pdfinfo failed (corrupt PDF?)'); return res
    npages = int(m.group(1)); res['pdf_pages'] = npages
    m = re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', info)
    pw, ph = (float(m.group(1)), float(m.group(2))) if m else (595.0, 842.0)
    res['producer'] = (re.search(r'Producer:\s*(.*)', info) or [None, ''])[1][:60]
    txt = run(['pdftotext', '-enc', 'UTF-8', pdf, '-'])
    pages = txt.split('\f')
    if len(pages) > npages: pages = pages[:npages]
    while len(pages) < npages: pages.append('')
    plen = [len(re.sub(r'\s+', '', p)) for p in pages]
    res['text_chars'] = sum(plen)
    res['translit_chars'] = sum(1 for ch in txt if ch in TRANSLIT)
    res['special_translit_chars'] = sum(1 for ch in txt if ch in SPECIAL)
    res['arabic_script_chars'] = len(ARABIC.findall(txt))
    # images
    il = run(['pdfimages', '-list', pdf]).splitlines()[2:]
    per = collections.defaultdict(list)
    for ln in il:
        f = ln.split()
        if len(f) < 14: continue
        try:
            pg = int(f[0]); typ = f[2]; w = int(f[3]); h = int(f[4]); xp = float(f[12]); yp = float(f[13])
        except ValueError:
            continue
        if typ not in ('image', 'stencil'): continue   # skip smask
        if w < 150 or h < 150: continue
        wpt = w / xp * 72 if xp > 0 else 0; hpt = h / yp * 72 if yp > 0 else 0
        per[pg].append((w, h, wpt, hpt))
    page_area = pw * ph
    cov = {}
    for pg, ims in per.items():
        cov[pg] = min(1.5, sum(min(a[2], pw * 1.6) * min(a[3], ph * 1.6) for a in ims) / page_area)
    img_pages = [pg for pg in range(1, npages + 1) if cov.get(pg, 0) >= 0.22]
    res['image_pages'] = len(img_pages)
    fac = [pg for pg in img_pages if plen[pg - 1] < 220]
    res['image_pages_low_text'] = len(fac)
    scanned_ratio = len(img_pages) / max(1, npages)
    res['scanned_ratio'] = round(scanned_ratio, 3)
    # ranges (allow gaps <= 2 pages: blank / divider pages)
    ranges = []
    for pg in fac:
        if ranges and pg - ranges[-1][1] <= 3: ranges[-1][1] = pg
        else: ranges.append([pg, pg])
    ranges = [r for r in ranges if sum(1 for p in fac if r[0] <= p <= r[1]) >= 5]
    facpages = [p for p in fac if any(r[0] <= p <= r[1] for r in ranges)]
    res['facsimile_ranges'] = ranges
    res['facsimile_pages'] = len(facpages)
    if facpages:
        big = [max(per[p], key=lambda a: a[0] * a[1]) for p in facpages]
        mw = int(statistics.median(a[0] for a in big)); mh = int(statistics.median(a[1] for a in big))
        res['facsimile_image_size'] = '%dx%d' % (mw, mh)
        nimg = statistics.median(len([a for a in per[p] if a[0] * a[1] >= 0.3 * max(b[0] * b[1] for b in per[p])]) for p in facpages)
        res['facsimile_images_per_pdf_page'] = nimg
        ratio = statistics.median(a[0] / a[1] for a in big)
        res['facsimile_aspect_w_over_h'] = round(ratio, 2)
        if nimg >= 2: res['spread'] = True
        elif ratio > 1.12: res['spread'] = True
        elif ratio < 0.95: res['spread'] = False
        else: res['spread'] = 'unknown'
    else:
        res['facsimile_image_size'] = None; res['spread'] = 'unknown'
    if facpages:
        res['facsimile_px_per_page'] = int(statistics.median(sum(a[0] * a[1] for a in per[p]) for p in facpages))
    # inline layout: manuscript image snippets on the same page as their transcription
    inl = [pg for pg in range(1, npages + 1) if cov.get(pg, 0) >= 0.07 and plen[pg - 1] >= 220]
    iranges = []
    for pg in inl:
        if iranges and pg - iranges[-1][1] <= 4: iranges[-1][1] = pg
        else: iranges.append([pg, pg])
    iranges = [r for r in iranges if sum(1 for p in inl if r[0] <= p <= r[1]) >= 8]
    inlp = [p for p in inl if any(r[0] <= p <= r[1] for r in iranges)]
    res['inline_facsimile_pages'] = len(inlp)
    res['inline_facsimile_ranges'] = iranges
    if inlp:
        bigi = [max(per[p], key=lambda a: a[0] * a[1]) for p in inlp]
        res['inline_image_size'] = '%dx%d' % (int(statistics.median(a[0] for a in bigi)), int(statistics.median(a[1] for a in bigi)))
    # folio markers on non-facsimile text
    facset = set(facpages)
    body = '\f'.join(p for i, p in enumerate(pages, 1) if i not in facset)
    best = []
    for name, pat, kind in MARKERS:
        seen = collections.OrderedDict(); ex = None; tot = 0
        lim = 3000 if kind == 'item' else 700
        for mm in pat.finditer(body):
            n = int(mm.group(1))
            if n == 0 or n > lim: continue
            key = (n, mm.group(2).lower())
            tot += 1
            if key not in seen:
                seen[key] = mm.start()
                if ex is None or len(seen) == 3: ex = mm.group(0).strip()
        keys = list(seen.keys()); inc = 0
        for a_, b_ in zip(keys, keys[1:]):
            if b_ > a_: inc += 1
        mono = inc / max(1, len(keys) - 1)
        best.append({'format': name, 'kind': kind, 'example': ex, 'distinct': len(seen), 'total': tot, 'monotone': round(mono, 2)})
    res['marker_candidates'] = [b_ for b_ in best if b_['distinct'] >= 5]
    pick = None
    order = [b_ for b_ in best if b_['distinct'] >= 8 and b_['monotone'] >= 0.7]
    if order:
        # prefer folio/page markers (list order = preference) when plausible w.r.t. the facsimile size
        need = max(8, 0.3 * max(res['facsimile_pages'], res.get('inline_facsimile_pages', 0) * 0.3))
        top = max(b_['distinct'] for b_ in order if b_['kind'] != 'item') if any(b_['kind'] != 'item' for b_ in order) else 0
        for b_ in order:
            if b_['kind'] == 'item': continue
            if b_['format'] == '[12]' and b_['distinct'] < 0.5 * top: continue
            if b_['distinct'] >= need and b_['distinct'] >= 0.35 * top:
                pick = b_; break
        if not pick:
            pick = max(order, key=lambda b_: b_['distinct'])
    if pick:
        res['folio_marker_format'] = '%s  (örn. "%s")' % (pick['format'], pick['example'])
        res['folio_marker_kind'] = pick['kind']
        res['folio_marker_count'] = pick['distinct']
    else:
        res['folio_marker_format'] = None; res['folio_marker_kind'] = None; res['folio_marker_count'] = 0
    # hat
    votes = collections.Counter(); mods = collections.Counter(); ctxs = []
    for mm in HAT_PAT.finditer(body):
        before = re.sub(r'\s+', ' ', body[max(0, mm.start() - 60):mm.start()])
        after = re.sub(r'\s+', ' ', body[mm.end():mm.end() + 40])
        if not (HAT_AFTER.search(after) or HAT_BEFORE.search(before)): continue
        if re.search(r'[“"]\s*$', before) and re.search(r'^\s*hat', after) and 'yaz' not in after: pass
        h = norm_hat(mm.group(2))
        votes[h] += 1
        if mm.group(1): mods[(mm.group(1).strip().lower(), h)] += 1
        if len(ctxs) < 8: ctxs.append((before[-60:] + '«' + mm.group(0) + '»' + after).strip())
    res['hat_votes'] = dict(votes.most_common(6))
    res['hat_modifiers'] = {'%s %s' % k: v for k, v in mods.most_common(5)}
    res['hat_contexts'] = ctxs
    # manuscript vs printed-book evidence
    low = body.lower()
    res['ms_terms'] = len(re.findall(r'müstensih|istinsah|yazma\b|yazması|yazma eser|varak|\bvr\.|nüsha', low))
    res['print_terms'] = len(re.findall(r'matbaa|matbu|matba‘a|matbaʿa|basılmış|basılmıştır|taş ?bas|tab[ʿ‘\']? ?(?:edil|olun)|baskısı|neşredil', low))
    # head text for manuscript identification
    res['head_text'] = re.sub(r'[ \t]+', ' ', '\n'.join(pages[:12]))[:6000]
    # sentences mentioning library / shelfmark
    lib = re.compile(r'(K[üu]t[üu]phane|Kitapl[ıi]ğ|Library|Biblioth|Müzesi|Arşiv|Koleksiyon|Yazma)', re.I)
    num = re.compile(r'(numara|\bno\b|\bnr\b|\bnu\b|kay[ıi]tl[ıi]|demirbaş)', re.I)
    sents = []
    flat = re.sub(r'\s+', ' ', '\n'.join(pages[:60]))
    for s in re.split(r'(?<=[.!?])\s+', flat):
        if 40 < len(s) < 420 and lib.search(s) and num.search(s) and re.search(r'\d', s):
            sents.append(s)
            if len(sents) >= 4: break
    res['ms_sentences'] = sents
    # qualification
    reasons = []
    if res['text_chars'] < 50000: reasons.append('metin katmanı yetersiz (%d karakter)' % res['text_chars'])
    elif res['translit_chars'] < 300 and res['arabic_script_chars'] < 20000: reasons.append('çeviriyazı harfleri yok (â/î/û/ḥ/ṣ.. = %d)' % res['translit_chars'])
    if scanned_ratio > 0.8 and npages > 30: reasons.append('tezin tamamı taranmış görüntü (sayfaların %%%d\'i resim; metin katmanı OCR olabilir)' % int(scanned_ratio * 100))
    inline_ok = res['inline_facsimile_pages'] >= 20 and scanned_ratio <= 0.8
    if res['facsimile_pages'] >= 10 and inline_ok: res['facsimile_layout'] = 'ayrı bölüm + metinle aynı sayfada'
    elif res['facsimile_pages'] >= 10: res['facsimile_layout'] = 'ayrı bölüm (tam sayfa görüntü)'
    elif inline_ok: res['facsimile_layout'] = 'metinle aynı sayfada (parça görüntü + çeviriyazı)'
    else: res['facsimile_layout'] = None
    if res['facsimile_pages'] < 10 and not inline_ok: reasons.append('tıpkıbasım bölümü bulunamadı (%d resim sayfası)' % res['facsimile_pages'])
    res['qualified'] = not reasons
    res['reject_reason'] = '; '.join(reasons) if reasons else None
    return res

if __name__ == '__main__':
    r = analyse(sys.argv[1])
    json.dump(r, sys.stdout, ensure_ascii=False, indent=1)
