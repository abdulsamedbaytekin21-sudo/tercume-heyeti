#!/bin/bash
# İndirilmiş bütün tezler için: tıpkıbasım sayfalarını çıkar → Kraken → hizala. Yapılmış olanları atlar.
cd /home/user/veri/tezveri
B=betik; Q=kuyruk_$(date +%H%M%S).txt; : > $Q
for f in /home/user/veri/tezler/*.pdf; do
  t=$(basename $f .pdf)
  [ -f $t/tipki.json ] && continue
  [ -d $t/sayfa ] && { python3 -c "import sys;sys.path.insert(0,'betik');from tipki_bul import bul;import json;json.dump(bul('$t'),open('$t/tipki.json','w'))"; continue; }
  timeout 600 python3 $B/tez_isle.py hazirla $t 14 >> $Q 2>/dev/null
done
echo "kuyruk: $(wc -l < $Q) sayfa"
/home/user/kraken-env/bin/python $B/kraken_toplu.py $Q 4 8 | tail -1
for d in */sayfa; do t=$(dirname $d); [ -f $t/hizali.jsonl ] && continue; ls $d/*.xml >/dev/null 2>&1 || continue; python3 $B/tez_isle.py hizala $t; done
echo TOPLU_BITTI
