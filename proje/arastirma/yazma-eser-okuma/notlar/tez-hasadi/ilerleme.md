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

## Güncel sayım (18 Aralık, 15:50 UTC)

- Kabul edilen satır: **3710** (70 yazma / hattat)
- Şüpheli (ayrı klasörde, eğitime katılmıyor): 415
- Sınamaya ayrılan yazmalar (6): 1008003, 264985, 469764, 481394, 578773, 648775

## Hat türüne göre (kabul)

| Hat | Satır | Yazma |
|---|---|---|
| nesih (harekesiz/küçük) | 1219 | 15 |
| harekeli nesih | 909 | 20 |
| talik | 692 | 13 |
| rik'a | 359 | 6 |
| nestalik | 339 | 9 |
| divanî | 130 | 6 |
| şikeste | 62 | 1 |

## Yazma başına

| Tez no | Hat | Kabul | Şüpheli |
|---|---|---|---|
| 375658 | talik | 267 | 4 |
| 522871 | nesih (harekesiz/küçük) | 263 | 23 |
| 1008003 | rik'a | 186 | 18 |
| 513563 | nesih (harekesiz/küçük) | 165 | 14 |
| 506840 | harekeli nesih | 138 | 8 |
| 669642 | nesih (harekesiz/küçük) | 128 | 14 |
| 262876 | nesih (harekesiz/küçük) | 123 | 3 |
| 1010761 | harekeli nesih | 103 | 9 |
| 648775 | nestalik | 99 | 4 |
| 469769 | nesih (harekesiz/küçük) | 96 | 60 |
| 558090 | harekeli nesih | 86 | 10 |
| 590515 | nesih (harekesiz/küçük) | 83 | 5 |
| 950933 | harekeli nesih | 79 | 4 |
| 878458 | nestalik | 77 | 12 |
| 585192 | rik'a | 76 | 0 |
| 568156 | nestalik | 74 | 3 |
| 902134 | nesih (harekesiz/küçük) | 74 | 5 |
| 546846 | harekeli nesih | 72 | 1 |
| 845074 | harekeli nesih | 72 | 5 |
| 561111 | talik | 70 | 4 |
| 850015 | talik | 65 | 5 |
| 239517 | harekeli nesih | 64 | 1 |
| 331180 | şikeste | 62 | 22 |
| 550335 | nesih (harekesiz/küçük) | 61 | 8 |
| 622927 | rik'a | 61 | 2 |
| 583052 | nesih (harekesiz/küçük) | 60 | 3 |
| 264985 | nesih (harekesiz/küçük) | 57 | 26 |
| 578773 | harekeli nesih | 57 | 0 |
| 397625 | divanî | 54 | 13 |
| 750080 | talik | 53 | 6 |
| 591109 | talik | 52 | 13 |
| 742728 | nesih (harekesiz/küçük) | 49 | 0 |
| 590340 | harekeli nesih | 43 | 2 |
| 446882 | nestalik | 41 | 13 |
| 515194 | talik | 40 | 2 |
| 754048 | talik | 40 | 2 |
| 386049 | talik | 38 | 5 |
| 469764 | talik | 38 | 26 |
| 670586 | harekeli nesih | 32 | 0 |
| 354045 | divanî | 27 | 3 |
| 625309 | harekeli nesih | 27 | 0 |
| 481394 | divanî | 24 | 0 |
| 642964 | harekeli nesih | 23 | 2 |
| 840693 | harekeli nesih | 22 | 21 |
| 755055 | nesih (harekesiz/küçük) | 21 | 7 |
| 950403 | harekeli nesih | 21 | 3 |
| 586770 | harekeli nesih | 17 | 3 |
| 783240 | nestalik | 17 | 3 |
| 545147 | rik'a | 16 | 1 |
| 679465 | nesih (harekesiz/küçük) | 16 | 0 |
| 776495 | harekeli nesih | 16 | 2 |
| 639203 | harekeli nesih | 15 | 0 |
| 795779 | harekeli nesih | 15 | 0 |
| 642519 | nestalik | 13 | 4 |
| 587088 | nesih (harekesiz/küçük) | 12 | 0 |
| 657104 | talik | 12 | 1 |
| 729155 | rik'a | 12 | 3 |
| 766294 | divanî | 12 | 0 |
| 603052 | nesih (harekesiz/küçük) | 11 | 0 |
| 707345 | talik | 9 | 1 |
| 732867 | divanî | 8 | 0 |
| 772793 | rik'a | 8 | 1 |
| 812182 | nestalik | 8 | 0 |
| 469766 | talik | 6 | 3 |
| 731565 | harekeli nesih | 6 | 0 |
| 811963 | nestalik | 5 | 0 |
| 822605 | nestalik | 5 | 0 |
| 868698 | divanî | 5 | 1 |
| 734809 | talik | 2 | 0 |
| 1010071 | harekeli nesih | 1 | 0 |
| 1034870 | rik'a | 0 | 1 |

## Deneme eğitimi paketi (nesih + talik)

- Eğitim: 39 hattattan 2.293 satır (nesih 1.039, harekeli nesih 730, talik 524)
- Sınama (eğitimde hiç görülmeyen 9 hattat): nesih 180, harekeli nesih 179, talik 168 satır
- Eğitimden önce (kraken-ppocrv6-medium, harekesiz ölçü): nesih %84,5 · harekeli nesih %87,1 · talik %75,5
- Eğik yazılmış satırlar eğitime ve ölçüme girmeden önce düzleştiriliyor (`duzelt.py`); talik sınamasında bu tek başına %63,4 → %75,5 fark etti.
- Kaggle defteri ve yönerge: `kaggle/osmanlica-nesih-talik.ipynb`, `kaggle/KAGGLE_NASIL.md`
