#!/bin/bash
# Tüm modelleri tüm test setlerinde ölçer (modeller paralel). Sonuçlar /home/user/veri/test/sonuc/<model>.txt
cd /home/user/veri/test; mkdir -p sonuc
K=/home/user/kraken-env/bin; M=/home/user/veri/modeller
declare -A MD=([medium]=$M/kraken-ppocrv6-medium.safetensors [small]=$M/kraken-ppocrv6-small.safetensors [phoenix]=$M/phoenix-arabic-manuscript-htr.mlmodel [hpmd]=$M/hpmd-farsca.safetensors)
olc() {
  ad=$1; m=${MD[$ad]}; o=sonuc/$ad.txt; : > $o
  suf=.$ad.txt; [ $ad = medium ] && suf=.kr.txt
  if [ $ad = medium ]; then until grep -q SURE ocr.log; do sleep 30; done
  else $K/kraken -d cpu -I "mas/satir/*/*.png" -I "baybars/satir/*/*.png" -o $suf ocr -s -m $m > /dev/null 2>&1; fi
  echo "## aocp (ham, NFD)" >> $o
  for d in /home/user/veri/aocp/*/; do echo -n "$(basename $d): " >> $o; $K/ketos -d cpu test -m $m -f alto -B 4 -u NFD $d*.xml 2>&1 | tr '\r' '\n' | grep -a "Character Accuracy" | head -1 >> $o; done
  if [ $ad != hpmd ]; then echo "## hpmd (ham, NFD)" >> $o
  for c in NLAI-5-15801 NLAI-5-11236 NLAI-5-11187 NLAI-5-21417; do echo -n "$c: " >> $o; $K/ketos -d cpu test -m $m -f page -B 4 -u NFD hpmd/dataset/*/*_${c}-*.xml 2>&1 | tr '\r' '\n' | grep -a "Character Accuracy" | head -1 >> $o; done; fi
  echo "## MAS (CER: ham / normalize)" >> $o; python3 /home/user/veri/betik/olc_grup.py mas/satir $suf >> $o
  echo "## Baybars (CER: ham / normalize)" >> $o; python3 /home/user/veri/betik/olc_grup.py baybars/satir $suf >> $o
  echo BITTI >> $o
}
for ad in medium small phoenix hpmd; do olc $ad & done; wait
echo HEPSI > sonuc/hepsi.ok
