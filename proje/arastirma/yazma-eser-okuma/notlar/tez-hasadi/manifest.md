# YÖK Ulusal Tez Merkezi — yazma eser çeviriyazı + tıpkıbasım tezleri (manifest özeti)
Bu dosya `manifest.json` dosyasının insan-okur özetidir. PDF'ler yalnızca yerel araştırma/eğitim amaçlıdır; yeniden dağıtılmaz, git'e eklenmez.
## Genel durum
- Klasördeki PDF: **141** (toplam 3.9 GB)
- Nitelikli (çeviriyazı metin katmanı + ≥10 sayfa el yazması tıpkıbasımı): **110**
- Elenen: **31**
- Nitelikli tezlerdeki tıpkıbasım PDF sayfası: **9324** (PDF sayfası başına yazma sayfa sayısı görsel tahminiyle ≈ **16327** yazma sayfası)

### Niteleme ölçütleri (otomatik)
1. `pdftotext` metin katmanı ≥ 50.000 karakter ve çeviriyazı harfleri (â î û ḥ ṣ ż ʿ …) ya da Arap harfli dizgi metin içeriyor.
2. Tıpkıbasım: en az 10 PDF sayfası, sayfanın ≥ %22'sini kaplayan gömülü görüntü + < 220 karakter metin (ya da ≥ 20 sayfada çeviriyazıyla aynı sayfada parça görüntü).
3. Tezin tamamı taranmış görüntü ise (sayfaların > %80'i resim) elenir.
4. Görsel denetim: her nitelikli tezden 1 tıpkıbasım sayfası küçük resim olarak incelendi; matbu (dizgi) çıkan ya da kullanışsız olanlar elle elendi.

## Dağılımlar (nitelikli 110 tez)
### Hat (yazı türü)

`hat` alanı: tezde belirtilen hat görselle uyumluysa tezden, değilse/yoksa **tek örnek sayfanın düşük çözünürlüklü görsel incelemesinden** alınmıştır (bkz. `hat_source`). Osmanlı bağlamında "talik" ve "nestalik" aynı ailedir. Görsel tahminler kesin paleografik tespit değildir.

| Hat sınıfı | Tez sayısı |
|---|---:|
| talik | 26 |
| harekeli nesih | 22 |
| nesih (harekesiz/küçük) | 19 |
| rik'a | 17 |
| nestalik | 14 |
| divanî | 10 |
| harekeli nesih/sülüs | 1 |
| şikeste | 1 |

### Dil

| Dil | Tez sayısı |
|---|---:|
| Osmanlı Türkçesi | 88 |
| Çağatay / Doğu Türkçesi | 10 |
| Eski Anadolu Türkçesi | 9 |
| Azerbaycan Türkçesi | 1 |
| Farsça | 1 |
| Farsça-Türkçe (sözlük) | 1 |

### Yüzyıl (başlık/özetten otomatik; eser veya nüsha tarihi olabilir)

| Yüzyıl | Tez sayısı |
|---|---:|
| 14 | 3 |
| 15 | 10 |
| 16 | 9 |
| 17 | 15 |
| 18 | 23 |
| 19 | 11 |
| 20 | 4 |
| belirsiz | 35 |

### Tür

| Tür | Tez sayısı |
|---|---:|
| mecmua | 24 |
| tarih | 14 |
| şer'iyye sicili | 12 |
| divan | 10 |
| divan defteri (mühimme/ahkâm) | 10 |
| dinî-edebî / diğer | 9 |
| münşeat / mektup / belge | 6 |
| hikâye / menakıb / destan | 5 |
| tefsir | 4 |
| sözlük | 4 |
| fıkıh / fetva | 3 |
| tıp | 3 |
| defter (diğer) | 3 |
| ilim (hesap, astronomi, tabir vb.) | 3 |

### Tıpkıbasım düzeni

| Düzen | Tez sayısı |
|---|---:|
| PDF sayfasında çift sayfa (spread) | 64 |
| PDF sayfasında 1 yazma sayfası | 30 |
| PDF sayfasında 2 çift sayfa (4 sayfa) | 15 |
| PDF sayfasında 3 çift sayfa (6 sayfa) | 1 |

- 90° döndürülmüş çift sayfa: 30 tez
- Çeviriyazıyla aynı sayfada parça görüntü (hüküm hüküm): 1 tez
- Kısmi tıpkıbasım (yalnızca örnek sayfalar): 5 tez

### Varak/sayfa işareti biçimi

| Biçim | Tez sayısı |
|---|---:|
| [12a] | 43 |
| 12a (satır başı / tek başına) | 16 |
| bulunamadı | 13 |
| 12a (metin içi) | 9 |
| Sayfa: 12 / Sahife No: 12 | 6 |
| (12a) | 6 |
| 12/3 (sayfa/hüküm no, satır başı) | 5 |
| [12] | 3 |
| Hüküm No: 12 / Belge No: 12 | 2 |
| 12a/1 (varak/satır) | 2 |
| [s. 12] / [S. 12] / [Sayfa 12] | 2 |
| /12a/ , |12a| , <12a> , -12a- | 1 |
| 12ᵃ | 1 |
| s. 12-H.K. 3 (sayfa-hüküm) | 1 |

## Nitelikli tezler

| Tez No | Yıl | Yazar | Başlık (kısaltılmış) | Tür | Dil | Yy | Hat | Tıpkıbasım PDF s. | Sayfa aralığı | Görüntü (px) | Düzen | Tarama | Varak işareti (adet) | Not |
|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|---|
| 354045 | 2013 | Osman Okumuş | Hicri 1000-1001/1592-1593 Tarihli 6 Numaralı Mühimme Zeyli Defteri: Öz | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 16 | divanî | 48 | 238–285 | 720x1024 | çift (90°) | gri | Sayfa: 12 / Sahife No: 12 ör. "Sayfa: 8" (84) |  |
| 385842 | 2014 | Musa Alper Yayvan | 96 numaralı Mühimme Defteri'nin transkripsiyonu ve değerlendirilmesi ( | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 17 | divanî | 381 | 43–426 | 1025x407 | metin içi parça | gri | Sayfa: 12 / Sahife No: 12 ör. "Sahife No: 102" (100) | hüküm görüntüleri çeviriyazıyla aynı sayfada (parça görüntü) |
| 397625 | 2015 | Nurullah Nehi̇r | 219 numaralı Mühimme Defterinin transkripsiyonu ve değerlendirilmesi ( | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 19 | divanî kırması / rik'a | 32 | 187–218 | 1730x1289 | çift | siyah-beyaz | [12] ör. "[1]" (25) |  |
| 481394 | 2017 | Yeli̇z Karataş | 18 numaralı Mühimme Zeyli Defteri (h.1013-1015/m.1604-1607) (vr.1-130) | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 17 | divanî | 129 | 537–665 | 726x1863 | çift (90°) | gri | /12a/ , ¦12a¦ , <12a> , -12a- ör. "-

59a/" (260) | bazı sayfalar hasarlı |
| 603073 | 2019 | Ari̇f Tunç | 62 numaralı Anadolu Ahkâm Defteri (Metin - Değerlendirme) | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | ? | divanî | 42 | 327–368 | 1385x1859 | çift | renkli | [12a] ör. "[2a]" (74) |  |
| 732867 | 2022 | Ömer Orhan Gündüz | 62 numaralı Mühimme Defteri'nin (h.995-996/m.1587-1588) transkripsiyon | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 16 | divanî | 79 | 382–460 | 1863x1179 | çift (90°) | renkli | 12/3 (sayfa/hüküm no, satır başı) ör. "3/12" (132) |  |
| 766294 | 2022 | Canan Karacagi̇l | 933 numaralı Mühimme Defteri (H.996/m.1588) (İnceleme-metin) | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | ? | divanî | 48 | 104–151 | 988x2141 | tek | siyah-beyaz | Sayfa: 12 / Sahife No: 12 ör. "Sayfa: 3" (76) |  |
| 816967 | 2023 | Emi̇ne Sümeyye Üstün | 2 numaralı Trabzon Ahkâm Defteri'nin transkripsiyon ve değerlendirilme | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | ? | divanî | 53 | 325–377 | 1296x2129 | çift | siyah-beyaz | s. 12-H.K. 3 (sayfa-hüküm) ör. "S.3–H.K.6" (97) |  |
| 828277 | 2023 | Hani̇fe Dursun | 2 No'lu Hadariye Defteri (s.52-100) transkripsiyon, değerlendirme ve m | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 17 | divanî | 25 | 151–175 | 1387x1956 | çift | siyah-beyaz | [s. 12] / [S. 12] / [Sayfa 12] ör. "[Sayfa: 53]" (49) |  |
| 868698 | 2024 | Sali̇h Sözcü | 63 numaralı Anadolu Ahkâm Defteri (Transkripsiyon ve değerlendirme) | divan defteri (mühimme/ahkâm) | Osmanlı Türkçesi | 18 | divanî | 127 | 844–970 | 1298x1747 | çift | siyah-beyaz | [12a] ör. "[2b]" (252) |  |
| 239517 | 2008 | Ayşe Tuba Tokay | Levhi'nin Gazavatname-i Sultan Süleyman'ı (giriş-gramer incelemesi-met | tarih | Eski Anadolu Türkçesi | 15 | harekeli nesih | 261 | 442–702 | 1664x2339 | tek | siyah-beyaz | 12a (satır başı / tek başına) ör. "2b" (260) |  |
| 506840 | 2018 | Hakan Yilmaz | İbn Kemâl (Kemâl Paşa-zâde): Tārīḫ-i İbn Kemāl / VI. Defter (İnceleme- | tarih | Osmanlı Türkçesi | ? | harekeli nesih | 93 | 209–303 | 1232x1994 | tek | siyah-beyaz | — (0) |  |
| 546846 | 2019 | Şükrü Olcay | Hikâyet-i Zuhûr-ı Âl-i Osmân (Metin, dil incelemesi, dizin-sözlük) | hikâye / menakıb / destan | Osmanlı Türkçesi | 19 | harekeli nesih | 79 | 344–422 | 1536x1024 | çift (90°) | renkli | [12a] ör. "[2b]" (151) |  |
| 549112 | 2019 | Selçuk Alan | Mehmet bin Hasan bin Ali el-Hüseyin Tabir-nâmesi (Metin-sadeleştirme-t | ilim (hesap, astronomi, tabir vb.) | Osmanlı Türkçesi | ? | harekeli nesih | 79 | 136–214 | 1325x1785 | çift (90°) | renkli | [12a] ör. "[2/a]" (158) |  |
| 558090 | 2019 | Zehra İnci̇ Tuğalan | Ravzatü'l-İnşâ (İnceleme-metin-tıpkıbasım-sözlük) | münşeat / mektup / belge | Osmanlı Türkçesi | ? | harekeli nesih | 101 | 283–383 | 2482x3510 | tek | siyah-beyaz | (12a) ör. "(1b)" (92) |  |
| 578773 | 2019 | Fatma Yeldan | Risâle-i Su'âl-i İblîs (Giriş- ses bilgisi- metin- dizinler- tıpkıbası | dinî-edebî / diğer | Osmanlı Türkçesi | ? | harekeli nesih | 87 | 340–426 | 2560x1920 | çift | renkli | [12a] ör. "[30a]" (144) |  |
| 586770 | 2019 | Yasemi̇n Çi̇men | Mesâil-i Fıkhiye (Vr. 55a-107a) giriş – inceleme – metin – dizinler –  | fıkıh / fetva | Osmanlı Türkçesi | 18 | harekeli nesih | 53 | 309–361 | 1256x876 | çift (90°) | renkli | [12a] ör. "[55a]" (106) |  |
| 590340 | 2019 | Erol Çeli̇k | Rodosî-zâde'nin Acâibü'l-Mahlûkât tercümesi [İnceleme metin sözlük tıp | ilim (hesap, astronomi, tabir vb.) | Osmanlı Türkçesi | ? | harekeli nesih | 13 | 674–686 | 974x1464 | tek | renkli | 12a (metin içi) ör. "002a" (331) | yalnızca 13 sayfa örnek; kısmi tıpkıbasım |
| 625309 | 2020 | Talha Di̇lben | Envârü'l-Âşıkîn'in Pertev Paşa nüshası (1b-132b) (Giriş, imla özellikl | dinî-edebî / diğer | Eski Anadolu Türkçesi | 15 | harekeli nesih | 10 | 706–715 | 1102x1473 | çift (90°) | renkli | [12a] ör. "[3b]" (266) | yalnızca 15 sayfa örnek; kısmi tıpkıbasım |
| 639203 | 2020 | Tuğba Arslan | Mustafa İbn Ali el-Muvakkit'in Risâle-i Usturlâb-ı Selîmî adlı eseri ( | ilim (hesap, astronomi, tabir vb.) | Osmanlı Türkçesi | 16 | harekeli nesih | 156 | 175–330 | 540x819 | tek | renkli | 12a (satır başı / tek başına) ör. "2a" (91) |  |
| 642964 | 2020 | Merve Yapici | Süleymaniye Kütüphanesi 1457 numarada kayıtlı mensur mecmua (İnceleme- | mecmua | Osmanlı Türkçesi | ? | harekeli nesih | 48 | 104–151 | 1256x942 | 2×çift | renkli | (12a) ör. "(87a)" (185) | PDF sayfası başına 2 çift sayfa |
| 670586 | 2018 | Yusuf Ersi̇n | Bibliothèque Nationale de France 1624 numaralı şiir mecmûası (inceleme | mecmua | Osmanlı Türkçesi | ? | harekeli nesih | 133 | 210–342 | 1337x1854 | tek | renkli | 12a (metin içi) ör. "77b" (106) |  |
| 731565 | 2022 | Paki̇ze Koç | Birmingham Üniversitesi Mingana Koleksiyonu'nda bulunan Türkçe bir ilm | fıkıh / fetva | Osmanlı Türkçesi | ? | harekeli nesih | 44 | 165–208 | 2122x1207 | çift (90°) | renkli | [12a] ör. "[2b]" (86) |  |
| 776495 | 2022 | Sali̇ha Boşnak | Muhyi Çelebi-Selimname (Giriş-metin-dizin-tıpkıbasım) | tarih | Osmanlı Türkçesi | ? | harekeli nesih | 40 | 341–380 | 1543x1069 | 2×çift | renkli | [12a] ör. "[2a]" (157) | PDF sayfası başına 2 çift sayfa |
| 795779 | 2022 | Şeri̇fe Özcan | Azîz Mahmûd Hüdâyî Dîvân-ı İlâhiyyât [54b-105b] (giriş-inceleme-metin- | divan | Osmanlı Türkçesi | 17 | harekeli nesih | 52 | 240–291 | 1621x1944 | çift | renkli | — (0) |  |
| 840693 | 2023 | Mehmet Aki̇f Ayvaz | Kurd Efendi tefsiri 1b-158a (Giriş-inceleme-metin-dizin-tıpkıbasım) | tefsir | Eski Anadolu Türkçesi | ? | harekeli nesih | 315 | 781–1095 | 1299x1850 | tek | renkli | [12a] ör. "[40b]" (234) |  |
| 845074 | 2024 | Feyza Doğu Baş | Şükrullah el-Amasyavî'nin Kitâbu Behceti't-Tevârîh'inin Mustafa el-Fâr | tarih | Eski Anadolu Türkçesi | 15 | harekeli nesih | 29 | 245–273 | 1181x1739 | çift (90°) | renkli | — (0) |  |
| 950403 | 2025 | Abdulkeri̇m Ti̇ryaki̇ | Müellifi bilinmeyen mensur bir fütüvvet-nâme (Çorum Hasanpaşa kütüphan | dinî-edebî / diğer | Osmanlı Türkçesi | 14 | harekeli nesih | 36 | 120–155 | 1344x1008 | 2×çift | renkli | [12a] ör. "[6a]" (132) | PDF sayfası başına 2 çift sayfa |
| 950933 | 2025 | İshak Algan | XVII. yüzyıla ait bir Mecmû'a-i Hikâyât (Vr.01-213) (İnceleme-metin-di | mecmua | Osmanlı Türkçesi | 17 | harekeli nesih | 215 | 1571–1785 | 1403x1024 | çift (90°) | siyah-beyaz | [12a] ör. "[55b]" (426) |  |
| 1002996 | 2026 | Emi̇ne Sucu | Dallas Kütüphanesi Pt.028 numarada kayıtlı şiir mecmuası(inceleme-meti | mecmua | Osmanlı Türkçesi | ? | harekeli nesih | 81 | 221–301 | 1181x861 | 2×çift | renkli | 12a (satır başı / tek başına) ör. "3b" (189) | PDF sayfası başına 2 çift sayfa |
| 1010071 | 2026 | Utku Özkan | Fransa Ulusal Kütüphanesi'nde Supplément Turc 361 numarasıyla kayıtlı  | mecmua | Osmanlı Türkçesi | 17 | divanî + harekeli nesih | 63 | 175–237 | 1297x1745 | çift | siyah-beyaz | 12a (metin içi) ör. "1a" (106) | tez: 1a-23b divanî, 23b-63a harekeli nesih (iki müstensih) |
| 1010761 | 2026 | Ali̇ Özkan | Âşık Paşazâde- Kitâb-ı Tevârîh-i Al-i Osman Vatikan nüshası 1b-101b (m | tarih | Eski Anadolu Türkçesi | 15 | harekeli nesih | 201 | 751–951 | 605x877 | tek | renkli | 12a (satır başı / tek başına) ör. "2b" (180) | satır numaraları eklenmiş |
| 304404 | 2011 | Reyhan Can | Seyyid Ali Hemedani Doğu Türkçesiyle bir mecmua: Giriş-metin-Türkiye T | mecmua | Çağatay / Doğu Türkçesi | ? | harekeli sülüs + talik | 94 | 342–435 | 705x585 | çift | renkli | 12a (metin içi) ör. "30b" (63) | Arapça dua metni harekeli sülüs, Türkçe/Farsça kısımlar talik (tez) |
| 262876 | 2010 | Selami̇ Karaduman | Oruç Beg Tarihi Manisa Nüshası (inceleme-metin-dizin) | tarih | Eski Anadolu Türkçesi | 15 | nesih | 97 | 387–483 | 1787x1340 | çift | renkli | 12a (satır başı / tek başına) ör. "3b." (177) |  |
| 264985 | 2010 | Emrah Bi̇lgi̇n | Ömer bin Sâlih el-Kırımî Tuhfetü'l-Fetâvâ (inceleme -tenkitli metin-tı | fıkıh / fetva | Osmanlı Türkçesi | 18 | nesih | 137 | 281–417 | 1243x1958 | çift (90°) | renkli | 12a (metin içi) ör. "24b" (258) |  |
| 469769 | 2017 | Ümran Karaca | İBB Atatürk Kitaplığı OE Yz 0321'de kayıtlı Tasavvuf   Mecmû'ası(İncel | mecmua | Osmanlı Türkçesi | ? | nesih | 113 | 188–300 | 2000x1524 | çift (90°) | renkli | [12a] ör. "[2b]" (208) |  |
| 513563 | 2018 | Gürkan Kanaatli | Hekîm-i Dendânî Mehmed Bin Ahmed'in Terceme-i Muhtasar-ı Müfîd Fî 'ilm | tıp | Osmanlı Türkçesi | 17 | nesih | 25 | 403–427 | 1116x1536 | çift (90°) | renkli | 12a/1 (varak/satır) ör. "18b/01" (49) |  |
| 522871 | 2018 | Can Çevi̇k | Naili Abdullah Paşa Defter-i Teşrifat  (metin-değerlendirme) | defter (diğer) | Osmanlı Türkçesi | ? | nesih | 111 | 233–343 | 856x1285 | çift | renkli | [s. 12] / [S. 12] / [Sayfa 12] ör. "(S. 1)" (209) |  |
| 550335 | 2019 | Hati̇ce Köşker | Mecmû'a-yı Bektaşiyye İsmail Baba (İnceleme-metin-tıpkıbasım) | mecmua | Osmanlı Türkçesi | 19 | nesih | 221 | 48–80, 96–241, 249–263, 267–279 … | 1180x1584 | tek | renkli | [12a] ör. "[110b]" (236) | tıpkıbasım sayfaları bölüm bölüm, çeviriyazı bölümleriyle dönüşümlü yerleştirilmiş |
| 583052 | 2019 | Adem Ayvali | 18. yüzyıl Osmanlı tarihine bir kaynak olarak el-Hâc İbrahim Edhem'in  | tarih | Osmanlı Türkçesi | 18 | nesih | 76 | 71–146 | 1000x1549 | tek | renkli | [12a] ör. "[3b]" (76) |  |
| 587088 | 2019 | Si̇nem Ceylan | Tefsirü'l-Cüzü'n-Nebe (İnceleme- metin- dizin- tıpkıbasım) | tefsir | Osmanlı Türkçesi | ? | nesih | 18 | 209–226 | 4882x3386 | çift | renkli | 12a (satır başı / tek başına) ör. "3a" (28) |  |
| 590515 | 2019 | Gökhan Bi̇lgi̇ç | Dervîş Muhammed Şifâyî, Şerh-i Şebistân-ı Hayâl (İnceleme-metin-sözlük | dinî-edebî / diğer | Osmanlı Türkçesi | 16 | nesih | 203 | 405–607 | 693x572 | çift | renkli, düşük çözünürlük | [12a] ör. "[2a]" (404) |  |
| 592191 | 2019 | Fatma Hannan | Molla Salih Efendi'nin Kâmûs El-Ervâm Fî Nizâmü'l-Kelâm (1-116a): (İnc | sözlük | Osmanlı Türkçesi | 17 | nesih | 119 | 931–1049 | 2381x3358 | çift (90°) | renkli | — (0) |  |
| 603052 | 2019 | Nuray Kaleli̇ | Tarih-i Muhasara-i Niş ve Feth-i Adakale (1737)(transkripsiyon ve değe | tarih | Osmanlı Türkçesi | 18 | nesih | 30 | 62–91 | 1011x1417 | tek | renkli | [12a] ör. "[2a]" (16) |  |
| 649577 | 2020 | Öznur Ali̇oğlu | Yirmisekiz Çelebi Mehmed Efendi'nin Fransa Sefaretnamesi Süleymaniye K | tarih | Osmanlı Türkçesi | 18 | nesih | 79 | 473–551 | 1255x628 | çift (90°) | renkli | (12a) ör. "(2b)" (158) |  |
| 656564 | 2021 | Emrah Gülüm | Ahmedî Dîvânı (inceleme-tenkitli metin-tıpkıbasım) | divan | Eski Anadolu Türkçesi | 14 | nesih | 276 | 1701–1976 | 1536x1024 | çift | renkli | [12a] ör. "[85a]" (13) |  |
| 669642 | 2021 | Ayberk Kurtgel | Gelibolulu Süruri Muslihi'd-din Mustafa bin Şa'ban: "Tefsirü'l- Kur'an | tefsir | Osmanlı Türkçesi | 16 | nesih (çok küçük) | 71 | 897–967 | 1473x1196 | çift | renkli | [12a] ör. "[122a]" (141) |  |
| 679465 | 2021 | Kasim Tutar | Ahmed Efendi bin Yahya Efendi el-Çelebı̇'nin "el-Kitāb-ı Şerh-i Şāhi | sözlük | Osmanlı Türkçesi | 16 | nesih | 78 | 244–321 | 1259x1950 | tek | renkli | [12a] ör. "[2a]" (78) |  |
| 742728 | 2022 | Şeyma Tümkor | Mensur Şehnâme tercümesi (III. cilt, vr. 451b-482a) (İnceleme-metin-di | hikâye / menakıb / destan | Osmanlı Türkçesi | 18 | nesih | 16 | 497–512 | 1280x1005 | 2×çift | renkli | 12a/1 (varak/satır) ör. "461a/01" (62) | PDF sayfası başına 2 çift sayfa; yalnızca 16 PDF sayfası |
| 755055 | 2022 | Yasi̇n Kaya | Kâtip ʿAlāʾuddîn Yūsuf'un Zübde Mine'l-Hisāb adlı eseri (Giriş – incel | sözlük | Osmanlı Türkçesi | 16 | nesih | 45 | 517–561 | 1872x1351 | çift | renkli | [12a] ör. "[2b]" (89) |  |
| 902134 | 2024 | Vasi̇h Zülfi̇kar | Menâkıb-ı Hazret-i Hamza (Hamza-nâme 64. cild) (inceleme-metin-özel ad | hikâye / menakıb / destan | Eski Anadolu Türkçesi | 14 | nesih | 59 | 157–215 | 1296x839 | 2×çift | renkli | [12a] ör. "[18b]" (228) | PDF sayfası başına 2 çift sayfa |
| 985543 | 2025 | Zeli̇ha Karatepe | Târîh-î Üngürüs notlar-metin-Türkiye Türkçesine aktarım- tıpkıbasım (1 | tarih | Osmanlı Türkçesi | 16 | nesih | 106 | 260–366 | 671x543 | çift (90°) | siyah-beyaz, düşük çözünürlük | [12a] ör. "[170a]" (208) |  |
| 375659 | 2014 | Bülent Özkuzugüdenli̇ | Hasan-ı Yezdî'nin Câmi'u't-Tevârîh-i Hasenî isimli eserinin Selçuklula | tarih | Farsça | 15 | nestalik | 86 | 604–689 | 1625x2275 | çift (90°) | renkli | [12a] ör. "[169b]" (172) |  |
| 446882 | 2016 | Muhammet Nalbat | Zevkî Divanı (İnceleme–metin–dizin–tıpkıbasım) | divan | Osmanlı Türkçesi | 17 | nestalik | 351 | 768–1118 | 972x1536 | tek | renkli | 12a (satır başı / tek başına) ör. "2b" (297) |  |
| 536910 | 2019 | Necla Esen | Mecmûʻa-i Eşʻâr (Süleymaniye Kütüphanesi, Ali Nihat Tarlan 21, 1b-50b, | mecmua | Osmanlı Türkçesi | 18 | nestalik | 51 | 168–218 | 1290x934 | çift (90°) | renkli | 12a (satır başı / tek başına) ör. "2b" (97) |  |
| 568156 | 2019 | Hi̇lal Özcan | Doğu Türkçesi Kur'ân Tefsiri (Zâriyât, Tûr, Necm, Kamer, Rahman, Vakıa | tefsir | Çağatay / Doğu Türkçesi | 15 | nesih / nestalik (küçük) | 98 | 422–525 | 390x567 | tek | renkli, düşük çözünürlük | — (0) |  |
| 595051 | 2019 | Eli̇f Mertol | Lûgat-i Farsî-Türkî (İnceleme-metin-tıpkıbasım) | sözlük | Farsça-Türkçe (sözlük) | ? | talik / nestalik | 24 | 99–145 | 1341x896 | 2×çift | renkli | — (0) | PDF sayfası başına 2 çift sayfa |
| 642519 | 2020 | Seda Kavalli | Şecere-i Harezmşâhî [300a-400b] (Giriş, transkripsiyonlu metin, incele | tarih | Çağatay / Doğu Türkçesi | 17 | nestalik | 21 | 635–655 | 1978x1341 | çift (90°) | renkli | [12a] ör. "[301a]" (203) | kısmi tıpkıbasım |
| 648775 | 2020 | Recep Yürümez | Çağatay şairi Harâbâtî'nin Fakr-nâmesi (İnceleme, çeviriyazı, dizin, e | dinî-edebî / diğer | Çağatay / Doğu Türkçesi | 18 | nestalik | 47 | 558–604 | 1299x1207 | çift | renkli | 12a (satır başı / tek başına) ör. "2b" (72) |  |
| 692168 | 2021 | Gulvira Darmenova | Çağatayca Mecmūèa-i Resáéil-i Èacíbe (İnceleme-metin-Türkiye Türkçesin | dinî-edebî / diğer | Çağatay / Doğu Türkçesi | 20 | nestalik | 125 | 273–397 | 758x1196 | tek | siyah-beyaz | 12/3 (sayfa/hüküm no, satır başı) ör. "009/7)" (53) | görsel olarak taşbaskıya benziyor; tez yazma olarak anıyor — doğrulanmalı; taşbaskı şüphesi |
| 764788 | 2022 | Şahi̇n Yildiz | Murtezâkulu Han Zafer Divanı (Giriş-inceleme-metin-dizin-tıpkıbasım) | divan | Osmanlı Türkçesi | 17 | nestalik | 76 | 563–638 | 1960x2847 | tek | siyah-beyaz fotokopi | — (0) |  |
| 783240 | 2023 | Mehmet Bulut | 18. yüzyıl Çağatay Türkçesiyle yazılmış Miftāḥu'l-Cinān (inceleme- met | dinî-edebî / diğer | Çağatay / Doğu Türkçesi | 18 | nestalik | 15 | 1127–1141 | 826x551 | çift (90°) | siyah-beyaz | [12a] ör. "[2b]" (400) | kısmi tıpkıbasım |
| 811963 | 2023 | Esra Geçer Uslu | Geç Dönem Çağatay Türkçesi ile yazılmış bir hikâye Güldestesi (İncelem | hikâye / menakıb / destan | Çağatay / Doğu Türkçesi | ? | nestalik | 75 | 163–237 | 800x1001 | tek | renkli | [12a] ör. "[2b]" (75) |  |
| 812182 | 2023 | Samet Onur | Harezm Türkçesinin İdil boyundaki tarihî seyri ve Nasîhatü's-Sâlihîn ( | tarih | Çağatay / Doğu Türkçesi | 15 | nestalik / nesih | 52 | 913–964 | 743x513 | 2×çift | siyah-beyaz | 12a (metin içi) ör. "64a" (47) | PDF sayfası başına 2 çift sayfa |
| 822605 | 2023 | Merve Koli̇kpinar | Çağatayca bir dinî hikâyeler mecmuası giriş-metin-çeviri-dizin-tıpkıba | mecmua | Çağatay / Doğu Türkçesi | ? | nestalik | 118 | 389–506 | 2323x1337 | çift (90°) | renkli | [12a] ör. "[4a]" (233) |  |
| 878458 | 2024 | Erhan Çakir | Mûnis Harezmî & Rızâ Âgehî, Firdevsü'l-İkbâl [380b-460a] (Giriş, trans | tarih | Çağatay / Doğu Türkçesi | 19 | nestalik | 16 | 891–906 | 1257x941 | 2×çift | renkli | — (0) | PDF sayfası başına 2 çift sayfa; 16 PDF sayfası |
| 279248 | 2010 | Nurullah Faydali | 18 Numaralı Kırşehir Şer'iyye Sicili'nin (H.1325-1326, R.1323, M.1907- | şer'iyye sicili | Osmanlı Türkçesi | 20 | rik'a | 100 | 256–356 | 1247x742 | tek | siyah-beyaz | Sayfa: 12 / Sahife No: 12 ör. "Sayfa 3" (97) |  |
| 396950 | 2013 | Ahmet Ari̇ | 233 Numaralı Seydişehir Şer'iyye Sicili: Değerlendirme ve transkripsiy | şer'iyye sicili | Osmanlı Türkçesi | 19 | rik'a | 79 | 218–296 | 1101x2242 | çift | siyah-beyaz | 12/3 (sayfa/hüküm no, satır başı) ör. "4/1" (73) |  |
| 545147 | 2019 | Burcu Koşar | Mahmȗd Fâ'iz dîvânı (İnceleme-metin-tıpkıbasım) | divan | Osmanlı Türkçesi | 19 | talik / rik'a (belirsiz) | 81 | 211–291 | 1257x1094 | çift (90°) | renkli | 12a (metin içi) ör. "2a" (97) |  |
| 585192 | 2019 | Mahi̇r Seli̇m Keski̇n | Derviş Selim Sırri Divanı (inceleme-metin-diliçi çeviri-dizin-tıpkıbas | divan | Osmanlı Türkçesi | 19 | talik / rik'a | 85 | 271–355 | 1148x1811 | tek | renkli | 12a (satır başı / tek başına) ör. "2b" (36) |  |
| 622927 | 2017 | Ahmet Şafak | H.1287-1295 tarihli Tuzla şer'iyye sicili üzerine bir dilincelemesi (İ | şer'iyye sicili | Osmanlı Türkçesi | ? | rik'a | 50 | 168–217 | 915x2012 | tek | renkli | [12a] ör. "[3a]" (46) | tereke/hesap kayıtlarında rakamlar |
| 625351 | 2020 | Sebehat Kütük | Oğuz Ergeç koleksiyonu mecmuası (inceleme-200b-250a transkripsiyonlu m | mecmua | Osmanlı Türkçesi | 18 | rik'a / talik | 101 | 330–430 | 1298x1730 | tek | renkli | 12a (satır başı / tek başına) ör. "213a" (75) |  |
| 633174 | 2020 | Murat Kaya | Abdurraûf Efendi'nin fetva defteri ve İslam hukuku açısından degerlend | defter (diğer) | Osmanlı Türkçesi | 20 | rik'a | 20 | 177–196 | 1386x924 | 2×çift | renkli | — (0) | PDF sayfası başına 2 çift sayfa; sayfa başına çözünürlük düşük |
| 639380 | 2020 | Peri̇han Patat | Tomarza I-3432 numaralı Nüfus Defteri, Tomarza II-3433 numaralı Nüfus  | defter (diğer) | Osmanlı Türkçesi | 19 | rik'a | 62 | 120–181 | 1485x1178 | 2×çift | renkli | — (0) | nüfus defteri; PDF sayfası başına 4 defter sayfası |
| 729155 | 2021 | Khalid Salim Sallam Salim | 19. yüzyıla ait Osmanlı istintak belgeleri üzerine bir dil incelemesi: | münşeat / mektup / belge | Osmanlı Türkçesi | 19 | rik'a | 72 | 783–856 | 1223x1591 | tek | renkli | [12a] ör. "[2a]" (27) | arşiv belgeleri (istintakname) |
| 765898 | 2022 | Mustafa Aksoy | İBB Atatürk Kitaplığı'nda MC_YZ_K0069 arşiv numarası ile kayıtlı Münşe | münşeat / mektup / belge | Osmanlı Türkçesi | ? | rik'a | 103 | 288–390 | 1241x1755 | çift (90°) | renkli | [12a] ör. "[2a]" (183) |  |
| 772793 | 2022 | Sedef Buğday | Tıp El Kitabı (Handbook of Medicine) filolojik inceleme-metin-dizin-tı | tıp | Osmanlı Türkçesi | 20 | rik'a / nesih (acemi el) | 114 | 205–320 | 768x948 | tek | renkli | [12a] ör. "[3b]" (101) |  |
| 832923 | 2023 | Fatma Güngör | Başkâtib-zâde Râgıb Bey Aile Mecmû'ası (Cönk) (1a-53b vr. )(inceleme-t | mecmua | Osmanlı Türkçesi | 19 | rik'a | 111 | 247–357 | 1329x2037 | tek | renkli | [12a] ör. "[53b]" (103) | cönk; birçok sayfa boş veya seyrek yazılı |
| 868255 | 2024 | Mehmet Gürzoğlu | Beyân-ı Erkânnâme-i Muhammed Alî (İnceleme–metin–tıpkıbasım) | dinî-edebî / diğer | Osmanlı Türkçesi | ? | rik'a | 30 | 83–112 | 605x442 | 2×çift | renkli | — (0) | 20. yy defteri; PDF sayfası başına 2 çift sayfa |
| 912632 | 2024 | Sali̇ha Adigüzel | Mehmed Tayfur Hâmid Efendi'nin hayatı, sanatı ve divançesi (İnceleme-m | divan | Osmanlı Türkçesi | ? | rik'a / talik | 40 | 112–151 | 1259x961 | 2×çift | siyah-beyaz | [12a] ör. "[3a]" (131) | PDF sayfası başına 2 çift sayfa |
| 914106 | 2024 | Ni̇lüfer Yilmaz | Hâlide Nusret Zorlutuna'nın eşi Aziz Bey'e yazdığı eski harfli mektupl | münşeat / mektup / belge | Osmanlı Türkçesi | ? | rik'a | 60 | 143–202 | 525x786 | tek | renkli | Hüküm No: 12 / Belge No: 12 ör. "Numero 5" (21) | 1926-27 şahsi mektuplar; satır numaraları eklenmiş |
| 1008003 | 2026 | Mert Yilmaz | İstanbul Üniversitesi Nadir Eserler Kütüphanesindeki TY00565 adlı numa | mecmua | Osmanlı Türkçesi | ? | rik'a | 53 | 464–516 | 1264x583 | 3×çift | renkli | 12a (satır başı / tek başına) ör. "2-b" (270) | PDF sayfası başına 3 çift sayfa; sayfa başına çözünürlük çok düşük |
| 1034870 | 2026 | Şeyda Nur Yildirim | Milli Kütüphane 06 mil yz a 3092/7 numaralı mecmua (66a-95a) inceleme- | mecmua | Osmanlı Türkçesi | ? | rik'a / talik | 30 | 152–181 | 977x658 | çift | renkli, düşük çözünürlük | [12a] ör. "[67a]" (57) |  |
| 190335 | 2006 | Ülkü Karakoç | Münşeât mecmuası Konya Mevlana Müzesi Kütüphanesi 7068 (inceleme-metin | münşeat / mektup / belge | Osmanlı Türkçesi | 18 | talik | 156 | 280–435 | 449x198 | çift (90°) | siyah-beyaz fotokopi, düşük kalite | [12a] ör. "[2b]" (310) |  |
| 320979 | 2011 | Adem Hamza | Türk edebiyatında el yazması bir Lugaz ve Muamma mecmuasının transkrip | mecmua | Osmanlı Türkçesi | ? | talik | 60 | 162–221 | 1602x450 | çift | renkli | [12a] ör. "[3a]" (113) |  |
| 356273 | 2013 | Davut Öz | 352 nolu Diyarbakır Şer'iye Sicilinin transkripsiyon ve değerlendirilm | şer'iyye sicili | Osmanlı Türkçesi | 19 | talik kırması | 10 | 336–345 | 723x1024 | çift | renkli (lekeli) | [12a] ör. "[3b]" (136) | yalnızca 10 sayfa örnek; kısmi tıpkıbasım |
| 360003 | 2013 | Adem Yavuz | H.1190/m. 1776 tarihli Bor Şerʻiyye Sicili   (İnceleme-Metin) | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik kırması | 57 | 173–229 | 1180x1240 | çift | renkli | (12a) ör. "(2b)" (112) |  |
| 375658 | 2014 | Emi̇ne Karabulut | 42 numaralı Rumeli Kazaskerliği ve Rumeli Sadareti Mahkemesi Defteri ( | şer'iyye sicili | Osmanlı Türkçesi | 17 | talik | 60 | 183–242 | 1252x1697 | çift | gri | [12a] ör. "[2a]" (114) |  |
| 386049 | 2014 | Mi̇raç Kiran | 1757/3 no'lu Samsun Şer'iyye Sicilinin transkripsiyonu ve değerlendiri | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik | 40 | 199–240 | 2191x3269 | çift | gri | (12a) ör. "(Vr.5b)" (46) | görüntü üzerine satır/kayıt numaraları eklenmiş |
| 441338 | 2016 | Fuat Turpcu | Karamanlı Nizâmî Divanı'nın yeni bir nüshası (Metin-nesre çeviri-tıpkı | divan | Eski Anadolu Türkçesi | 15 | talik | 46 | 289–334 | 558x909 | çift (90°) | siyah-beyaz fotokopi, düşük kalite | 12a (metin içi) ör. "3a" (8) |  |
| 469764 | 2017 | Di̇lek Ünlü | Münşe'ât Mecmû'ası (İBB Atatürk Kitaplığı-T 816 T 816 1)(İnceleme-meti | münşeat / mektup / belge | Osmanlı Türkçesi | 18 | talik | 57 | 210–266 | 2000x1393 | çift | renkli | [12a] ör. "[28b]" (110) |  |
| 469766 | 2017 | Ahmet Günay | Havâss-ı Refîa Mahkemesi'ne ait 15/203-1 numaralı   şer'iyye sicili (H | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik | 46 | 363–408 | 1618x562 | çift | gri | Hüküm No: 12 / Belge No: 12 ör. "Belge No: 3" (248) |  |
| 469768 | 2017 | Mehmet Teksöz | 77 numaralı Sivas Şer'iyye sicili (H.1195 / M. 1780-1781)  transkripsi | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik kırması | 44 | 251–294 | 1774x489 | çift | siyah-beyaz | Sayfa: 12 / Sahife No: 12 ör. "Sayfa 45" (13) |  |
| 471050 | 2017 | Saddam Çokur | XVII. Yüzyıl şâiri Azâkî'nin derlediği şiir mecmûası (İnceleme-metin-t | mecmua | Osmanlı Türkçesi | 17 | talik | 101 | 255–355 | 1517x1116 | çift | renkli (filigranlı) | 12a (satır başı / tek başına) ör. "81b" (148) |  |
| 515194 | 2018 | Erhan Özdemi̇r | Klasik bir şiir mecmuası (İnceleme - metin - tıpkıbasım) | mecmua | Osmanlı Türkçesi | ? | talik | 82 | 118–199 | 1052x1536 | tek | siyah-beyaz | [12] ör. "[3]" (81) |  |
| 561111 | 2019 | Bi̇lal Aktaş | 626 numaralı Diyarbakır Şer'iyye Sicili'nin transkripsiyonu ve değerle | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik kırması | 34 | 145–178 | 1180x1774 | çift | renkli | 12/3 (sayfa/hüküm no, satır başı) ör. "DŞS. 3/1" (21) |  |
| 591109 | 2019 | Esra Nur Hançerli̇ | Mecmû'a-i Eş'âr (22 SEL 2207/2) inceleme-metin-sözlük-tıpkıbasım | mecmua | Osmanlı Türkçesi | ? | talik | 59 | 101–159 | 1386x1038 | çift (90°) | renkli | [12a] ör. "[3a]" (115) |  |
| 594990 | 2019 | Funda Ocak | Amasyalı Akif Divanı (İnceleme-metin-tıpkıbasım) | divan | Osmanlı Türkçesi | 18 | talik | 49 | 144–192 | 1454x1180 | çift (90°) | renkli | 12a (satır başı / tek başına) ör. "2b" (87) |  |
| 657104 | 2020 | Hali̇me Kara | Memî Cân Efendi'nin "Lübbü'l-Usûl fî Mâ'rifeti Tarîkati'l-Vusûl" adlı  | dinî-edebî / diğer | Osmanlı Türkçesi | 16 | talik | 125 | 176–300 | 1019x1532 | tek | renkli | [12] ör. "[2]" (109) |  |
| 658850 | 2021 | Melek Nuredi̇ni̇ | Mecmûa-i Sultan Ahmed (İnceleme-çeviri yazı metin ve MESTAP'a göre tas | mecmua | Osmanlı Türkçesi | 17 | talik | 171 | 501–671 | 1252x1861 | tek | renkli | 12a (satır başı / tek başına) ör. "80a" (143) |  |
| 661548 | 2021 | Kevser Akbaş | Rızâ'î'nin Mecmû'a-i İstihrâc'ı (metin-tıpkıbasım) | mecmua | Osmanlı Türkçesi | 17 | talik | 47 | 94–140 | 494x698 | çift (90°) | renkli, düşük çözünürlük | — (0) |  |
| 707345 | 2021 | İrem Ayşe Kiliç | Mecmûʿa-i Eşʿâr ve Fevâid (45 HK 8434) inceleme tıpkıbasım | mecmua | Osmanlı Türkçesi | ? | talik | 64 | 143–206 | 1707x992 | çift | renkli | 12a (satır başı / tek başına) ör. "2b" (104) |  |
| 721835 | 2022 | Esra Rumeysa Cantürü | Milli kütüphane'deki 2519 no'lu şiir mecmuası (İnceleme-metin-nesre çe | mecmua | Osmanlı Türkçesi | ? | talik | 56 | 298–353 | 1085x805 | çift | renkli | 12ᵃ ör. "3ᵇ" (49) |  |
| 734809 | 2022 | Büşra Kartal Özgen | 59 Numaralı Amasya Şer'îye Sicil Defteri'nin transkripsiyon ve değerle | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik kırması | 66 | 442–507 | 1211x1447 | çift | siyah-beyaz (mikrofilm) | 12/3 (sayfa/hüküm no, satır başı) ör. "3/1" (119) |  |
| 750080 | 2022 | Büşra Oran | Süleymaniye Kütüphanesi Fatih bölümü 4078 numarada kayıtlı şiir mecmûa | mecmua | Osmanlı Türkçesi | ? | talik | 14 | 154–167 | 911x680 | 2×çift | renkli | 12a (metin içi) ör. "40b" (55) | PDF sayfası başına 2 çift sayfa |
| 754048 | 2022 | Burcu Sibiç | 18. yüzyıla ait bir tıp metni: Fazlızâde Mehmed Çelebi'nin Müfredât-ı  | tıp | Osmanlı Türkçesi | 18 | talik | 147 | 1614–1760 | 1384x1038 | 2×çift | renkli | [12a] ör. "[1b]" (532) | PDF sayfası başına 2 çift sayfa |
| 785581 | 2022 | Eli̇f Eyi̇bi̇l | 58 Numaralı Amasya Şer'iyye Sicil Defteri'nin transkripsiyon ve değerl | şer'iyye sicili | Osmanlı Türkçesi | 18 | talik kırması | 59 | 453–511 | 1213x1447 | çift | siyah-beyaz (mikrofilm) | Sayfa: 12 / Sahife No: 12 ör. "Sayfa/ 3" (110) |  |
| 812101 | 2023 | Meryem Kisakol | Fransa Ulusal Kütüphanesi Turc 373 numarada kayıtlı şiir mecmuası (İnc | mecmua | Osmanlı Türkçesi | 15 | talik | 77 | 234–310 | 1365x1930 | çift (90°) | renkli | [12a] ör. "[7b]" (141) |  |
| 850015 | 2024 | Mohammed Adil Omar Aldoore | Defterdar Sarı Mehmed Paşa'nın Kitâb-ı Güldeste adlı eserinin Berlin P | hikâye / menakıb / destan | Osmanlı Türkçesi | 18 | talik | 92 | 122–213 | 756x1089 | çift (90°) | renkli | (12a) ör. "(28a)" (180) |  |
| 331180 | 2013 | Şafak Gelgeç | Mîrzâ Alî-Nakî-i Merâgî'nin Emsâl ü Naşâyih-i Türkî-Dîvân-ı Merâgî: İn | divan | Azerbaycan Türkçesi | ? | şikeste | 32 | 349–380 | 1982x1100 | çift | renkli | — (0) |  |

## Elenen tezler

| Tez No | Yıl | Başlık (kısaltılmış) | PDF s. | Metin (karakter) | Eleme nedeni |
|---|---|---|---:|---:|---|
| 36274 | 1994 | Nev'i-zade Atayi divanı, kısmi tahlil-metin (2. cilt) | 894 | 0 | metin katmanı yetersiz (0 karakter); tezin tamamı taranmış görüntü (sayfaların %100'i resim; metin katmanı OCR olabilir) |
| 186492 | 2005 | Mecmu'a-i Münşeat TDK Ktp. A.363/1 (inceleme-metin-tıpkıbasım) | 295 | 539104 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 219832 | 2008 | Zafer-nâme-i Ali Paşa (transkrip ve değerlendirme) | 114 | 181959 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 263871 | 2010 | 86 numaralı Mühimme Defteri'nin özetli transkripsiyonu ve değerlendirilmesi | 249 | 468149 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 283979 | 2012 | Süleymaniye Kütüphanesi Hamidiye Kitaplığı 1186'da kayıtlı Mecmû'a-i Eş'ar (vr.  | 253 | 254167 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 326888 | 2013 | H. 1324-1328 tarihli Kırşehir-Çiçekdağı Şer'iyye Sicili'nin transkripsiyon ve de | 419 | 605817 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 350144 | 2012 | İlm-i Tıbb/Muhammed bin Hasan et-Tabîb: Dil incelemesi-metin-dizin-tıpkıbasım | 207 | 298056 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 357750 | 2014 | Menâkıbnâme-Şeyh Gavrî: İnceleme–metin–dizin–tıpkıbasım | 436 | 0 | metin katmanı yetersiz (0 karakter); tezin tamamı taranmış görüntü (sayfaların %100'i resim; metin katmanı OCR olabilir) |
| 391253 | 2015 | 168 No'lu Vidin Şer'iyye Sicili transkripsiyon ve değerlendirme | 309 | 344964 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 415750 | 2015 | Süleymaniye Kütüphanesi Es'ad Efendi bölümü 3424 numaralı şiir mecmuası (Mecmû'a | 301 | 256581 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 447855 | 2016 | Ahmed Hayâtî-yi Elbistânî'nin Şerh-i Tuhfe-yi Vehbî adlı eseri "Şerhü Tuhfeti'l- | 961 | 1815569 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 461228 | 2017 | Süleymaniye Kütüphanesi Atıf Efendi bölümü 2254 numaradaki şiir mecmuası (99b-14 | 250 | 0 | metin katmanı yetersiz (0 karakter); tezin tamamı taranmış görüntü (sayfaların %100'i resim; metin katmanı OCR olabilir) |
| 505772 | 2018 | 73 Numaralı Mühimme Defterinin transkripsiyonu ve değerlendirmesi (121-276) | 340 | 504135 | tıpkıbasım bölümü bulunamadı (5 resim sayfası) |
| 529949 | 2018 | Münşeât mecmûası: Mekâtîb ve Tahrîrât numûneleri (İBB Atatürk Kitaplığı- t816 mü | 225 | 349438 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 531300 | 2018 | 3 Numaralı Amasya Şer'iyye Sicili'nin transkripsiyon ve değerlendirmesi | 322 | 566920 | tıpkıbasım bölümü bulunamadı (9 resim sayfası) |
| 531722 | 2018 | Ramazân-Zâde'nin Târîh-i Nişâncı Paşa isimli eserinin  tahlil ve metin tenkidi | 874 | 1434123 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 585193 | 2019 | Doğu Türkçesi Kasîde-i Bürde şerhi (İnceleme-metin-aktarım-dizin-tıpkıbasım) | 890 | 758363 | tam sayfa tıpkıbasım yok: yalnızca Arapça beyitlerin küçük görüntüleri metin içine yerleştirilmiş (Türkçe şerhin görüntüsü yok) |
| 605293 | 2019 | 1 numaralı Erzurum Ahkâm Defterinin transkripsiyonu ve değerlendirilmesi (s.131- | 362 | 550982 | tıpkıbasım bölümü bulunamadı (5 resim sayfası) |
| 620102 | 2020 | Târîh-i Güzîde (Nusret-nâme) [1b-48a] (giriş, transkripsiyonlu metin, dizin sözl | 321 | 264553 | tıpkıbasım bölümü bulunamadı (5 resim sayfası) |
| 693277 | 2021 | من "فتاوى الأسكوبي" قسم العبادات والنّكاح والطّلاق تحقيق ودراسة من النّاحية الفق | 267 | 339465 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 698273 | 2021 | Galatat-ı Terceme 6. Defteri  (inceleme-metin- dizin- tıpkıbasım) | 178 | 169238 | matbu eser (Galatat-ı Terceme, 1888-1906 baskıları) — tıpkıbasım dizgi baskı, el yazması değil |
| 726190 | 2022 | Süleymaniye Kütüphanesi Esad Efendi 3301'deki inşâ metinleri | 195 | 379389 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 751528 | 2022 | Terceme-i Şerhu'l Fi Şerh-i Risale-i İbn Zeydun (İnceleme-tenkitli metin-sözlük- | 947 | 965628 | matbu nüsha esas alınmış (tezde 'eserin matbusu olan 5062 numaralı nüsha') — tıpkıbasım dizgi baskı |
| 790327 | 2022 | 'Abdu'ṣ-ṣamed Diyārbekrī Nevādirü't-tevārīḫ: 16.yüzyılda Mısır'da ilk Türkçe tar | 1410 | 1954473 | tıpkıbasım bölümü bulunamadı (8 resim sayfası) |
| 801873 | 2022 | İdrîs-i Bidlîsî'nin Heşt Bihişt'inin V. ve VI. ketibelerinin metin neşri ve muht | 775 | 1490147 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 852215 | 2023 | 13/1 nolu Dubrovnik Ahkam Defterine göre Osmanlı Venedik ilişkilerinde (1603/4-1 | 374 | 656401 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 868714 | 2024 | Süleymaniye Yazma Eser Kütüphanesi; Esad Efendi Koleksiyonu 3375 Numaralı Mecmua | 301 | 658105 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 884489 | 2024 | Deşîşî Mehmed'in et-Tuhfetü's-Seniyye İle'l-Hazreti'l-Haseniyye isimli Farsça-Tü | 1747 | 3090084 | tıpkıbasım bölümü bulunamadı (9 resim sayfası) |
| 894581 | 2024 | İran Kitabhane-i şûrâ-yı millî 8577'deki mecmua-i Türkî (Vr. 1-21)(İnceleme - çe | 95 | 103965 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 923610 | 2025 | Ferec Baʿde'ş-Şidde'nin gramatikal dizini (Arapça sürüm 1b-46a) | 480 | 789738 | tıpkıbasım bölümü bulunamadı (0 resim sayfası) |
| 1038105 | 2026 | Mecmûʻa-i tevârîh-i Ahmed Lutfî (1b-55a) | 403 | 315241 | tıpkıbasım bölümü bulunamadı (5 resim sayfası) |

## Notlar

- `facsimile_ranges` 1-tabanlı PDF sayfa numaralarıdır; aralık içinde tek tük boş/ara sayfa olabilir.
- `spread`, `ms_pages_per_pdf_page`, `rotated_90`, `scan_quality`, `hat_visual` alanları tek örnek sayfanın görsel incelemesine dayanır; tezin tamamı için doğrulanmalıdır.
- `folio_marker_format` otomatik bulunmuştur; `folio_marker_candidates` diğer adayları verir. Dizin bölümlerindeki "12a/5" türü atıflar sayımı şişirebilir; satır eşleştirmede tez tez doğrulayın.
- Arama/indirme yöntemi: `yok.py` (aynı klasörde).
