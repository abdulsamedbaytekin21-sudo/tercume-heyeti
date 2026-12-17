# Kraken'i görmediği verilerle sınamak için test seti adayları (17 Aralık 2026)

Bu notun amacı şu: kraken-ppocrv6 modelinin eğitimde **hiç görmediği**, ama hem görüntüsü hem de Arap harfli transkripsiyonu olan yazma verilerini bulmak.

## Modelin eğitildiği veriler

Bunlar test için kullanılamaz. Kaynak, HF `small-models-for-glam/kraken-ppocrv6-medium` model kartı.

- **Arapça:** Agapet, OpenITI/arabic_ms_data (iskandar dahil), Muharaf, OpenITI/arabic_print_data, RASAM, TariMa ve sentetik matbu Arapça.
- **Osmanlıca:** arabic_ms_data içindeki tek bir yazma (Üsküdarî Çukrikçizâde, Altıparmak risalesi) ve OpenITI matbu verisi.
- **Farsça:** arabic_ms_data içindeki Hâfız Divanı ve Sa'dî Gülistan, OpenITI matbu verisi.
- Model kartına göre Osmanlıca test sonucu %5,9 harf hatası, ama bu sayı yalnızca 451 satıra dayanıyor ve satırların çoğu matbu.

Daha önce yaptığımız ölçümlerin bu listeyle ilişkisi:

- **McGill yazmaları:** listede yok, yani gerçekten görülmemiş veri.
- **AraMS-28k:** listede yok, görülmemiş veri.
- **MAKHZAN Osmanlıca satırları:** listede yok. Ancak aynı OpenITI çevresinden geliyor, bu yüzden dikkatli yorumlanmalı.

## Bulunan adaylar

"Doğrulandı" şu anlama geliyor: bağlantı açıldı ve veri görüldü.

### Osmanlıca

| Veri | Hat | Satır düzeyi mi | Boyut | Lisans | Durum | Fayda |
|---|---|---|---|---|---|---|
| **OpenITI/aocp_ms_eval** (GitHub) | Karışık; yaklaşık 10 Türkçe yazma (BnF suppl. turc 984, Leipzig Cod. Turc. 104, Gotha A 1632, Diez A quart 67/95, Schoemann V 5, McGill 40…) | Evet, ALTO formatında | 79 yazma, 113 sayfa (Arapça ve Farsça dahil) | Belirtilmemiş | Doğrulandı (dosya listesi görüldü) | Yüksek |
| **OpenITI MAKHZAN v2026.1.2**, Osmanlıca yazmalar ve ACDC-Evaluation alt kümesi | Nesih ağırlıklı; ACDC'de talik, rik'a, divanî, nestalik | Evet | ACDC: 17 yazma, 30 sayfa, 544 satır | CC BY-NC-SA 4.0 | Doğrulandı, ama Zenodo bulut makinesinden indirilemiyor | Yüksek |
| **Osmanlica.com rik'a test seti** | Rik'a, son dönem yazışmaları | Evet | 85 sayfa, 1.575 satır | "Araştırma amaçlı" | Kısmen doğrulandı: satır listesi GitHub'da (umute642-boop/RikaOCR), resimler sitede | Yüksek (tek gerçek rik'a seti) |
| **OttomanNLP/CHURRO-Ottoman-Turkish-Subset** (HF) | Temeşvarlı Osman Ağa hatıratı (BL Or. 3213, 1724), tek el | Hayır, sayfa düzeyinde | 236 sayfa | Kartta CC-BY-4.0, ana set yalnızca araştırma | Doğrulandı | Orta-yüksek (satırları bizim hizalamamız gerekir) |

### Arapça

| Veri | Hat | Boyut | Lisans | Fayda |
|---|---|---|---|---|
| **maximazzik/MAS** (HF, ICDAR 2026) | Nesih, talik, nestalik; 1197–1904 tarihli; 9 eser (3'ü Farsça, 1'i Çağatayca) | 11.841 satır (test: 2.369) | "other" | Yüksek |
| **calfa-ai/baybars** (HF) | Sîret-i Baybars, BnF; 19. yüzyıl Levant nesihi | 546 sayfa, 15.567 satır | Etalab 2.0 (açık) | Yüksek |
| **sherif1313/Historical-Arabic-Handwritten-OCR** (Medine İslam Üniversitesi kütüphanesi) | 8 kitap | 40 sayfa, sayfa düzeyinde | Apache-2.0 | Orta-yüksek |
| **U4RASD/omar-al-saleh-manuscripts-segments** | Tek el, 1951–1965 | Yaklaşık 18 bin satır | CC BY 4.0 (erişim onayı gerekiyor) | Orta (yeni dönem) |
| RASM2018/2019 (British Library / Katar Dijital Kütüphanesi) | Bilim yazmaları, 10.–19. yüzyıl | 120 sayfa | Kamu malı | Yüksek, ama indirme denenemedi |

### Farsça

| Veri | Hat | Boyut | Lisans | Fayda |
|---|---|---|---|---|
| **saeed5959/persian_handwritten_dataset (HPMD)**, İran Millî Kütüphanesi | Şikeste yaklaşık 3.000 satır, nestalik yaklaşık 630 satır | 223 sayfa, PAGE XML | CC BY-NC 4.0 | Yüksek (bulunan tek açık şikeste seti) |

HPMD için bir not: içindeki Hâfız Divanı nüshası (NLAI-5-19596) metin olarak eğitim verisiyle örtüşüyor. Onu dışarıda bırakıp diğer nüshaları kullanmak gerekiyor.

## Elenenler

- **Latin harfli çeviriyazı olanlar:** Akis-Ottoman, ottoman-ocr-8k.
- **Yalnızca satır çizgisi olup metni olmayanlar:** BADAM, seccily satır bölütleme seti.
- **Kelime ya da harf düzeyinde olanlar:** VML-HD, PHCR-DB25.
- **Yazma değil, matbu ya da modern el yazısı olanlar:** KHATT ve benzerleri.

## Önerilen sıra

1. **aocp_ms_eval içindeki Türkçe yazmalar.** Hemen indirilebilir ve hatları çeşitli.
2. **MAS'ın Arapça ve Farsça test satırları.** Talik ve nestalik içeriyor.
3. **HPMD şikeste ve nestalik.**
4. **Baybars'tan bir örnek.**
5. **Osmanlica.com rik'a seti.** Resimler siteden alınmalı; ağ izni gerekecek.
6. **MAKHZAN ACDC alt kümesi.** Zenodo'dan indirilmesi gerekiyor; Mac'ten indirilebilir.
