#!/bin/bash
# Kullanım: kraken_calistir.sh TEZNO [paralel=4]   → her sayfa için .xml (segment + ocr)
source /home/user/kraken-env/bin/activate
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /home/user/veri/tezveri/$1/sayfa || exit 1
ls *.png | while read f; do [ -s "${f%.png}.xml" ] || echo "$f"; done | \
  xargs -P ${2:-4} -I{} sh -c 'kraken -d cpu -x -i {} $(basename {} .png).xml segment -bl ocr -m /home/user/veri/modeller/kraken-ppocrv6-medium.safetensors >/dev/null 2>&1 || echo HATA {}'
echo BITTI $(ls *.xml | wc -l)
