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
