#!/usr/bin/env python3
"""YÖK Ulusal Tez Merkezi (tez.yok.gov.tr) arama + PDF indirme yardımcıları.

Nasıl çalışır (Aralık 2026 itibarıyla site düzeni):
  1. GET  /UlusalTezMerkezi/tarama.jsp            -> JSESSIONID çerezi (cookie jar şart)
  2. POST /UlusalTezMerkezi/SearchTez             -> 302 -> tezSorguSonucYeni.jsp
       * "Gelişmiş Arama" formu (islem=4): keyword, nevi (1=Tez Adı, 2=Yazar, 3=Danışman,
         4=Konu, 5=Anahtar Kelime, 6=Özet, 7=Tümü), tip (1=yazıldığı gibi, 2=kelimenin içinde)
       * "Detaylı Arama" formu (islem=2): TezAd, Metin (özet), Dizin, TezNo, AdSoyad,
         izin (1=izinli, 2=izinsiz), yil1, yil2, Tur, Dil ...  (boş yil1/yil2/Enstitu "0"
         olarak gönderilmeli, yoksa "Geçersiz sorgulama" döner)
     Sonuç sayfası TÜM kayıtları tek HTML'de döndürür (üst sınır 2000 kayıt). Her kayıt bir
     <div class="result-card" data-kayitno=... data-tezno=...> kartıdır; "Tez No: N" metni ve
     sayfa sonundaki referenceData JSON'u (author/year/subject/type/lang/yer/title) vardır.
  3. GET  getTezPdf.jsp?kayitNo=..&tezNo=..       -> izinliyse <a href='TezGoster?key=...'>
     (izinsizse pdfizinsiz.png ikonu döner, bağlantı yoktur)
  4. GET  TezGoster?key=...                       -> application/pdf (attachment {TezNo}.pdf)
  5. GET  tezBilgiDetay.jsp?kayitNo=..&tezNo=..   -> JSON: danisman, yer, trOzet, enOzet ...

kayitNo/tezNo şifreli kimlikleri oturumlar arasında sabittir (Aralık 2026'da denendi: başka bir
JSESSIONID ile de çalışıyor); yine de download(tez_no) kayıt verilmezse önce TezNo ile arama yapar.
Üyelik/giriş gerekmez. "izin=1" süzgeci yalnızca PDF'i açık tezleri döndürür; kesin durum
getTezPdf.jsp yanıtından anlaşılır. Çok kelimeli "Metin" (özet) aramaları kelimelerin VE'si gibi
davranır, kalıp araması değildir.

Örnek:
    import yok
    rs = yok.search(title_keyword="tıpkıbasım", izin=True)        # ~490 kayıt
    rs = yok.search(abstract="tıpkıbasım", izin=True)              # ~780 kayıt
    rs = yok.search(title_keyword="sicil", abstract="orijinal", izin=True)
    yok.download(rs[0]["tez_no"], rec=rs[0])                       # -> /home/user/veri/tezler/{TezNo}.pdf
    yok.detail(rs[0])["trOzet"]                                    # Türkçe özet

Tüm HTTP istekleri curl ile yapılır (proxy CA'sı ortamdan gelir; -k KULLANILMAZ).
İstekler arasında en az MIN_DELAY saniye beklenir.
"""
import html as _html
import json
import os
import re
import subprocess
import sys
import time

BASE = "https://tez.yok.gov.tr/UlusalTezMerkezi/"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
JAR = os.environ.get("YOK_COOKIE_JAR", "/tmp/yok_cookies.txt")
MIN_DELAY = 2.5
_last = [0.0]
_session_ok = [False]

NEVI = {"title": 1, "author": 2, "advisor": 3, "subject": 4, "keyword": 5,
        "abstract": 6, "all": 7}


class YokError(Exception):
    pass


def _wait():
    d = MIN_DELAY - (time.time() - _last[0])
    if d > 0:
        time.sleep(d)
    _last[0] = time.time()


def _curl(url, data=None, out=None, referer=None, ajax=False, max_time=600):
    """Run curl. data: list of (k, v) -> POST urlencoded. Returns (http_code, body|None, ctype)."""
    _wait()
    cmd = ["curl", "-sS", "-L", "-A", UA, "-b", JAR, "-c", JAR, "--max-time", str(max_time),
           "--retry", "2", "--retry-delay", "5",
           "-H", "Accept-Language: tr-TR,tr;q=0.9,en;q=0.5",
           "-w", "\n%{http_code}\t%{content_type}"]
    if referer:
        cmd += ["-e", referer]
    if ajax:
        cmd += ["-H", "X-Requested-With: XMLHttpRequest"]
    if data is not None:
        for k, v in data:
            cmd += ["--data-urlencode", "%s=%s" % (k, v)]
    if out:
        cmd += ["-o", out]
    cmd.append(url)
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        raise YokError("curl rc=%d: %s" % (p.returncode, p.stderr.decode("utf-8", "replace")[:300]))
    raw = p.stdout
    i = raw.rfind(b"\n")
    tail = raw[i + 1:].decode("ascii", "replace").split("\t")
    code = int(tail[0])
    ctype = tail[1] if len(tail) > 1 else ""
    body = None if out else raw[:i].decode("utf-8", "replace")
    return code, body, ctype


def start_session(force=False):
    if _session_ok[0] and not force:
        return
    if force and os.path.exists(JAR):
        os.remove(JAR)
    code, body, _ = _curl(BASE + "tarama.jsp")
    if code != 200:
        raise YokError("tarama.jsp HTTP %d" % code)
    _session_ok[0] = True


def _parse_results(page):
    """Parse tezSorguSonucYeni.jsp HTML -> list of dicts."""
    out = []
    m = re.search(r"Arama sonucunda\s+(\d+)\s+kayıt bulundu", page)
    total = int(m.group(1)) if m else None
    # reference metadata blocks:  "13": { "meta": { "author": "...", ... } }
    meta = {}
    for mm in re.finditer(r'"(\d+)":\s*\{\s*"meta":\s*(\{.*?\})\s*\}', page, re.S):
        try:
            meta[mm.group(1)] = json.loads(mm.group(2))
        except Exception:
            d = {}
            for k, v in re.findall(r'"(\w+)":\s*"((?:[^"\\]|\\.)*)"', mm.group(2)):
                d[k] = v
            meta[mm.group(1)] = d
    cards = re.split(r'<div class="result-card"', page)[1:]
    for c in cards:
        idx = re.search(r'data-index="(\d+)"', c)
        kn = re.search(r'data-kayitno="([^"]+)"', c)
        tn = re.search(r'data-tezno="([^"]+)"', c)
        no = re.search(r"Tez No:</strong>\s*(\d+)", c)
        ti = re.search(r'<div class="card-title">\s*(.*?)\s*</div>', c, re.S)
        if not (idx and no):
            continue
        md = meta.get(idx.group(1), {})
        title = md.get("title") or _html.unescape(re.sub(r"\s+", " ", ti.group(1))) if ti else ""
        out.append({
            "tez_no": int(no.group(1)),
            "author": md.get("author", ""),
            "year": int(md["year"]) if str(md.get("year", "")).isdigit() else None,
            "title": title.strip(),
            "university": md.get("yer", "").strip(" /"),
            "type": md.get("type", ""),
            "subject": md.get("subject", ""),
            "lang": md.get("lang", ""),
            "izinli": None,          # filled by izin filter or pdf_link()
            "_kayitno": kn.group(1) if kn else None,
            "_tezno": tn.group(1) if tn else None,
        })
    return out, total


def search(title_keyword=None, abstract=None, keyword=None, tez_no=None, author=None,
           izin=None, year_from=None, year_to=None, simple=None, field="title", contains=False):
    """Search the catalogue.

    Detailed form (default): title_keyword -> TezAd, abstract -> Metin, keyword -> Dizin,
      izin: True -> only izinli, False -> only izinsiz, None -> all.
    Simple form: simple="word", field in NEVI, contains=True -> 'kelimenin içinde geçsin'.
    Returns list of {tez_no, author, year, title, university, type, subject, lang, izinli}.
    Raises YokError if the site caps the result (2000) so the caller can narrow by year.
    """
    start_session()
    if simple is not None:
        data = [("keyword", simple), ("keyword1", ""), ("keyword2", ""), ("ops_field", "and"),
                ("ops_field1", "and"), ("nevi", str(NEVI[field])), ("tip", "2" if contains else "1"),
                ("islem", "4"), ("-find", "  Bul")]
    else:
        data = [("uniad", ""), ("Universite", ""), ("uni_yoksis_id", ""), ("source", "TR"),
                ("ensad", ""), ("Enstitu", "0"), ("abdad", ""), ("ABD", "0"), ("Konu", ""),
                ("Tur", "0"), ("yil1", str(year_from or 0)), ("yil2", str(year_to or 0)),
                ("izin", {None: "0", True: "1", False: "2"}[izin]), ("Durum", "3"),
                ("TezAd", title_keyword or ""), ("Dil", "0"), ("AdSoyad", author or ""),
                ("DanismanAdSoyad", ""), ("Dizin", keyword or ""),
                ("TezNo", str(tez_no or "")), ("Metin", abstract or ""),
                ("islem", "2"), ("Bolum", "0"), ("-find", "  Bul")]
    code, page, _ = _curl(BASE + "SearchTez", data=data, referer=BASE + "tarama.jsp")
    if code != 200:
        raise YokError("SearchTez HTTP %d" % code)
    res, total = _parse_results(page)
    if simple is None and izin is not None:
        for r in res:
            r["izinli"] = bool(izin)
    search.last_total = total
    return res


search.last_total = None


def pdf_link(rec):
    """rec from search() in the *current* session -> TezGoster URL or None (izinsiz)."""
    code, body, _ = _curl(BASE + "getTezPdf.jsp?kayitNo=%s&tezNo=%s" % (rec["_kayitno"], rec["_tezno"]),
                          referer=BASE + "tezSorguSonucYeni.jsp", ajax=True)
    if code != 200:
        raise YokError("getTezPdf HTTP %d" % code)
    m = re.search(r"href='(TezGoster\?key=[^']+)'", body)
    rec["izinli"] = bool(m)
    return BASE + m.group(1) if m else None


def detail(rec):
    """Abstract / advisor / institute JSON for a search() record of the current session."""
    code, body, _ = _curl(BASE + "tezBilgiDetay.jsp?kayitNo=%s&tezNo=%s" % (rec["_kayitno"], rec["_tezno"]),
                          referer=BASE + "tezSorguSonucYeni.jsp", ajax=True)
    if code != 200:
        raise YokError("tezBilgiDetay HTTP %d" % code)
    body = body.strip()
    try:
        return json.loads(body, strict=False)
    except Exception:
        d = {}
        for k in ("danisman", "yer", "trOzet", "enOzet", "anahtarKelimeTr", "anahtarKelimeEn"):
            m = re.search(r'"%s":\s*"(.*?)"\s*(?:,\s*"\w+":|\}\s*$)' % k, body, re.S)
            if m:
                d[k] = m.group(1)
        return d


def download(tez_no, dest_dir=HERE, max_mb=250, rec=None):
    """Download {tez_no}.pdf into dest_dir. Returns path, or None if not izinli / too large.

    rec: optional record from a search() made in THIS session (saves one request).
    """
    path = os.path.join(dest_dir, "%d.pdf" % int(tez_no))
    if os.path.exists(path) and os.path.getsize(path) > 10000:
        return path
    if rec is None:
        res = search(tez_no=tez_no)
        res = [r for r in res if r["tez_no"] == int(tez_no)]
        if not res:
            raise YokError("tez %s not found" % tez_no)
        rec = res[0]
    url = pdf_link(rec)
    if not url:
        return None
    tmp = path + ".part"
    _wait()
    cmd = ["curl", "-sS", "-L", "-A", UA, "-b", JAR, "-c", JAR, "--max-time", "1800",
           "--max-filesize", str(int(max_mb * 1024 * 1024)),
           "-e", BASE + "tezSorguSonucYeni.jsp", "-o", tmp,
           "-w", "%{http_code}\t%{content_type}\t%{size_download}", url]
    p = subprocess.run(cmd, capture_output=True)
    info = p.stdout.decode("ascii", "replace").split("\t")
    size = os.path.getsize(tmp) if os.path.exists(tmp) else 0
    if p.returncode == 63 or size > max_mb * 1024 * 1024:   # exceeded --max-filesize (chunked: cut mid-way)
        if os.path.exists(tmp):
            os.remove(tmp)
        raise YokError("too large (> %d MB)" % max_mb)
    if p.returncode != 0 or info[0] != "200":
        if os.path.exists(tmp):
            os.remove(tmp)
        raise YokError("download failed rc=%d http=%s %s" % (p.returncode, info[0], p.stderr.decode("utf-8", "replace")[:200]))
    with open(tmp, "rb") as f:
        head = f.read(5)
    if head != b"%PDF-":
        os.remove(tmp)
        raise YokError("not a PDF (ctype=%s, %d bytes)" % (info[1] if len(info) > 1 else "?", size))
    os.rename(tmp, path)
    return path


if __name__ == "__main__":
    # örnek:  python3 yok.py search "tıpkıbasım"   |   python3 yok.py download 1002996
    if len(sys.argv) >= 3 and sys.argv[1] == "search":
        rs = search(title_keyword=sys.argv[2], izin=True)
        for r in rs:
            print(r["tez_no"], r["year"], r["author"], "|", r["title"])
        print(len(rs), "kayıt (izinli)", file=sys.stderr)
    elif len(sys.argv) >= 3 and sys.argv[1] == "download":
        for t in sys.argv[2:]:
            print(download(int(t)))
    else:
        print(__doc__)
