# Tez hasadı — ilerleme (18 Aralık 2026)

Yöntem: tezlerdeki yazma sayfaları Kraken ile yalnızca satır satır **kesiliyor**; hangi satırın tezdeki hangi
okunuşa denk geldiğini ve Arap harfli karşılığını Opus alt ajanları yazıyor; sonra `ajan_denetle.py` (token
harcamadan) her satırı sınıyor: Latin okunuş tezde gerçekten var mı, sıra doğru mu, Arap harfli etiket Latin
okunuşla tutarlı mı.

## Şu ana kadar (23 tez / hattat denendi)

- Kabul: 913 satır · Şüpheli (ayrı tutuluyor): 225 · Ret: 76
- Verimli tezler (hattat başına 50–100+ satır): 1008003, 1010761, 239517, 262876, 506840, 513563, 469769,
  331180, 264985, 469764, 546846, 397625
- Verimsiz çıkanlar ve nedeni:
  - İki sayfa tek resimde taranmış (356273, 375658, 386049, 522871): satır kesimi iki sayfayı birleştiriyordu.
    **Düzeltildi** (`ajan_hazirla.py` artık sağ/sol sayfayı ayırıyor); bu tezler yeniden veriliyor.
  - Eğik / çapraz yazılmış satırlar (360003, 469766, 515194, 471050): mevcut satır kesici bunları kesemiyor.
  - Okunuşu bulunamayan / yalnız özet içeren tezler (1010071, 1034870).
- Artık ajanlara verilecek sayfalar önce geometriyle puanlanıyor (`ajan_gorev.py`): eğik, düşük çözünürlüklü
  ya da dağınık kesilmiş sayfalar baştan eleniyor; boşa token gitmiyor.

## Maliyet ölçüsü

- Sayfa başına yaklaşık 40 bin token; 8 görevlik bir tur yaklaşık 1,1 milyon token.

## Not

Veri (tez PDF'leri, satır resimleri, etiketler) bu depoya **konmuyor**; depo herkese açık. Yalnız betikler ve
sayım notları burada.

## Güncel sayım (18 Aralık, 10:50 UTC)

- Kabul edilen satır: **2213** (60 yazma / hattat)
- Şüpheli (ayrı klasörde, eğitime katılmıyor): 296
- Sınamaya ayrılan yazmalar (5): 1008003, 264985, 469764, 578773, 648775

## Hat türüne göre (kabul)

| Hat | Satır | Yazma |
|---|---|---|
| nesih (harekesiz/küçük) | 722 | 14 |
| harekeli nesih | 565 | 18 |
| talik | 434 | 11 |
| rik'a | 188 | 4 |
| nestalik | 181 | 8 |
| şikeste | 62 | 1 |
| divanî | 61 | 4 |

## Yazma başına

| Tez no | Hat | Kabul | Şüpheli |
|---|---|---|---|
| 375658 | talik | 156 | 1 |
| 522871 | nesih (harekesiz/küçük) | 137 | 7 |
| 1008003 | rik'a | 108 | 16 |
| 513563 | nesih (harekesiz/küçük) | 101 | 12 |
| 506840 | harekeli nesih | 99 | 3 |
| 1010761 | harekeli nesih | 87 | 8 |
| 262876 | nesih (harekesiz/küçük) | 84 | 2 |
| 469769 | nesih (harekesiz/küçük) | 72 | 41 |
| 239517 | harekeli nesih | 64 | 1 |
| 331180 | şikeste | 62 | 22 |
| 264985 | nesih (harekesiz/küçük) | 57 | 26 |
| 669642 | nesih (harekesiz/küçük) | 54 | 3 |
| 742728 | nesih (harekesiz/küçük) | 49 | 0 |
| 561111 | talik | 48 | 3 |
| 446882 | nestalik | 41 | 13 |
| 622927 | rik'a | 41 | 0 |
| 902134 | nesih (harekesiz/küçük) | 41 | 3 |
| 515194 | talik | 40 | 2 |
| 754048 | talik | 40 | 2 |
| 558090 | harekeli nesih | 39 | 3 |
| 648775 | nestalik | 39 | 2 |
| 469764 | talik | 38 | 26 |
| 546846 | harekeli nesih | 38 | 0 |
| 397625 | divanî | 36 | 9 |
| 590515 | nesih (harekesiz/küçük) | 36 | 1 |
| 850015 | talik | 36 | 0 |
| 878458 | nestalik | 34 | 8 |
| 950933 | harekeli nesih | 33 | 3 |
| 845074 | harekeli nesih | 32 | 4 |
| 585192 | rik'a | 27 | 0 |
| 550335 | nesih (harekesiz/küçük) | 25 | 3 |
| 386049 | talik | 24 | 5 |
| 568156 | nestalik | 24 | 1 |
| 591109 | talik | 23 | 6 |
| 642964 | harekeli nesih | 23 | 2 |
| 583052 | nesih (harekesiz/küçük) | 22 | 0 |
| 840693 | harekeli nesih | 22 | 21 |
| 590340 | harekeli nesih | 21 | 1 |
| 755055 | nesih (harekesiz/küçük) | 21 | 7 |
| 950403 | harekeli nesih | 21 | 3 |
| 578773 | harekeli nesih | 20 | 0 |
| 586770 | harekeli nesih | 17 | 3 |
| 783240 | nestalik | 17 | 3 |
| 776495 | harekeli nesih | 16 | 2 |
| 639203 | harekeli nesih | 15 | 0 |
| 642519 | nestalik | 13 | 4 |
| 587088 | nesih (harekesiz/küçük) | 12 | 0 |
| 657104 | talik | 12 | 1 |
| 729155 | rik'a | 12 | 3 |
| 766294 | divanî | 12 | 0 |
| 603052 | nesih (harekesiz/küçük) | 11 | 0 |
| 670586 | harekeli nesih | 11 | 0 |
| 750080 | talik | 11 | 5 |
| 732867 | divanî | 8 | 0 |
| 812182 | nestalik | 8 | 0 |
| 469766 | talik | 6 | 3 |
| 731565 | harekeli nesih | 6 | 0 |
| 811963 | nestalik | 5 | 0 |
| 868698 | divanî | 5 | 1 |
| 1010071 | harekeli nesih | 1 | 0 |
| 1034870 | rik'a | 0 | 1 |
