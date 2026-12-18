#!/bin/bash
# toplu.sh'in hazırlık aşamasına sondan yardım eder: listeyi tersten işler, sayfaları aynı kuyruğa ekler.
cd /home/user/veri/tezveri; Q=$1
ls /home/user/veri/tezler/*.pdf | sort -r | xargs -P 3 -I{} bash -c 't=$(basename {} .pdf); [ -f $t/tipki.json ] || [ -d $t/sayfa ] || timeout 600 python3 betik/tez_isle.py hazirla $t 14 >> '$Q' 2>/dev/null'
echo TERS_BITTI
