# Model karşılaştırması: görülmemiş test setleri (17 Aralık 2026)

Bu ölçümde hiçbir modele ince ayar yapılmadı. Karşılaştırılan modeller:

| Kısa ad | Model | Lisans |
|---|---|---|
| **medium** | kraken-ppocrv6-medium | Apache-2.0 |
| **small** | kraken-ppocrv6-small | Apache-2.0 |
| **phoenix** | factlogic/phoenix-arabic-manuscript-htr | CC BY-NC-SA |
| **hpmd** | HPMD deposundaki Farsça (şikeste ve nestalik) Kraken modeli | |

## A. Sayfa üzerinde işaretli satırlar (ALTO/PAGE): doğru harf oranı

Bu bölümdeki oranlar hareke ve yazım farklarını da hata sayıyor.

| Yazma | medium | small | phoenix | hpmd |
|---|---|---|---|---|
| Osm. Gotha A 1632 | **91,4** | 88,9 | 90,0 | 61,8 |
| Osm. Leipzig Cod. Turc. 104 | **85,1** | 84,9 | 82,5 | 71,2 |
| Osm. McGill MS 40 | **89,0** | 83,4 | 83,6 | 66,5 |
| Osm. Diez A quart 67 | **83,5** | 81,7 | 78,7 | 63,6 |
| Osm. Diez A quart 95 | **83,4** | 79,9 | 75,2 | 63,5 |
| Osm. Schoemann V 5 | **72,6** | 65,1 | 59,0 | 38,1 |
| Osm. BnF suppl. turc 984 | **67,9** | 62,8 | 60,2 | 46,1 |
| Farsça şikeste NLAI-5-15801 | **74,5** | 69,4 | 56,4 | (kendi verisi) |
| Farsça nestalik NLAI-5-11236 | **71,1** | 57,0 | 39,3 | (kendi verisi) |
| Farsça nestalik NLAI-5-11187 | **81,2** | 70,7 | 54,2 | (kendi verisi) |
| Farsça NLAI-5-21417 | **66,6** | 61,3 | 53,2 | (kendi verisi) |

## B. Hazır kesilmiş satır resimleri: harf hatası (CER, normalize)

Bu bölümde düşük değer daha iyi.

| Eser (hat, istinsah) | medium | small |
|---|---|---|
| Tarih-i Taberî (talik, 1346) | **7,8** | 10,7 |
| Nasîhatü'l-mülûk (nesih, 1676) | **15,8** | 22,6 |
| Delâilü'l-hayrât (nesih, 19. yy) | **17,7** | 31,7 |
| Hulâsatü'l-hisâb (nestalik, 19. yy) | **18,2** | 23,1 |
| el-Mülahhas (nestalik, 17. yy) | **22,7** | 27,5 |
| Kitâbü't-Tefhîm (talik, 1197) | **28,4** | 34,9 |
| Gülşen-i Râz (nestalik, 19. yy) | **29,2** | 36,0 |
| Hakanî Zîci (talik, 1414) | **31,7** | 35,6 |
| Mevlid-i Şerîf (nestalik, 1904, Çağatayca) | **34,9** | 40,3 |
| Baybars ms1 / ms2 / ms3 | **8,5 / 11,6 / 10,2** | 12,6 / 16,4 / 13,9 |

Phoenix ve hpmd bu bölümde %60–80 hata verdi. Bu sonuç adil değil: bu iki model satırı sayfadan kendi taban çizgisi yöntemiyle kesilmiş görmeye alışık, hazır kesilmiş resimleri iyi okuyamıyor. Bu yüzden onları yalnızca A bölümüne göre karşılaştırıyoruz.

## Sonuç

**medium** her sette birinci. Temel model olarak doğru seçim. Yapılamayan karşılaştırma:
- **htr-ottoman** (Zenodo 23502722) bulut makinesinden indirilemiyor. Kendi raporundaki harf hatası %26.
