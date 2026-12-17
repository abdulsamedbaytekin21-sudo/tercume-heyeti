# Doğrulama turu (17.12.2026): "Doğrulanmış yazma metin kaynakları" raporundaki açık kalemler

Bu turda Türkiye'deki siteler doğrudan açıldı: tez.yok.gov.tr, dergipark.org.tr, ekitap.yek.gov.tr, devletarsivleri.gov.tr, kadisicilleri.org ve isam.org.tr. acikbilim.yok.gov.tr (502) ve islamansiklopedisi.org.tr (Cloudflare) yine açılmadı.

On iki tez PDF'i `/home/user/veri/tezler/` klasörüne indirildi. Hepsi YÖK'te "İzinli" olarak işaretli. Yalnızca incelemek için indirildiler (pdftotext). **Hiçbir yere commit edilmemeli.**

Tablolarda kullanılan durumlar:
- **DOĞRULANDI:** Rapordaki bilgi kaynakta doğrudan görüldü.
- **DÜZELTİLDİ:** Raporda yanlış, eksik ya da belirsiz olan bilgi kaynakla düzeltildi.
- **BULUNAMADI:** Kaynak aranmasına rağmen bulunamadı.

YÖK Tez kayıtları https://tez.yok.gov.tr/UlusalTezMerkezi/ adresinde "Tez No" ile aranabilir.

**Tez PDF'lerinde varak işareti var mı?** Raporda "metin içinde [12a] gibi işaret hiçbir PDF'te görülemedi" deniyordu. Bu iddia **DÜZELTİLDİ**. İndirilen tezlerin hepsi metin içinde varak işareti veriyor, ama biçimler farklı:
- köşeli parantez: [39a], [82b], [108-b]
- satır başında: (31b), 23-a
- dipnotta: "H:50b", "25a:"
- kaside başında: "92ᵃ"
- şiir başlığının sağında: 3b

Bu yüzden tez başına ayrı bir ayrıştırıcı (parser) yazmak gerekecek.

---

## 1. YÖK Tez

| Kalem | Rapordaki iddia | Doğrulanan (Tez No / kaynak) | Durum |
|---|---|---|---|
| Yazma Bağışlar 1457 | Merve Yapıcı, Balıkesir YL 2020. "Metni hem Latin hem eski harfle veriyor." Hat belirtilmemiş. | **Tez No 642964**, Balıkesir Ü. YL 2020, İzinli.<br>Hat: nesih, kısmen harekeli. 95 vr.<br>Çeviriyazıda (31b) biçiminde 245 varak işareti var.<br>**"Eski harfli metin" bölümü (4.5, PDF s. ~104–151) dizilmiş Arap harfli metin DEĞİL; yazmanın fotoğraf tıpkıbasımı.** Yani tez Latin çeviriyazı ile tam tıpkıbasım veriyor. Arap harfli hazır metin yok. | DÜZELTİLDİ |
| Fatih 4078 | Marmara'da iki tez, vr. 1–30 ve 25a–50b. Hat tahmini talik/nesih. | Marmara'da üç tez var, üçü de İzinli; birlikte vr. 1–100'ü kapsıyor:<br>• **277457**: M.S. Yavuz 2010, vr. 1–30<br>• **750080**: B. Oran 2022, 25a–50b<br>• **227322**: Ö. Seçkin Güleryüz 2008, 51a–100b<br>750080: Hat "düzgün talik", yazma 100 vr. Varak dipnotta veriliyor ("25a: …"). Tıpkıbasım PDF s. ~145–168'de. | DÜZELTİLDİ (üçüncü tez eklendi, hat talik) |
| Fatih 4206, Hikâyet-i Zuhûr | İÜ tezi; beş nüsha arasında tek tam nüsha; PDF açık. | **Tez No 546846**, Ş. Olcay, İstanbul Ü. 2019, İzinli.<br>Beş nüshanın üçü eksik. Fatih 4206 eksiksiz nüsha ve esas alınmış.<br>Hat: harekeli nesih, istinsah 1264/1847. Eser 139 varaklık mecmuanın ilk 76 varağında.<br>Varak işareti [39a]. **Yazmanın tamamının tıpkıbasımı ekte** (PDF s. ~344–428). | DOĞRULANDI (hat: harekeli nesih) |
| Atıf Efendi 2254, vr. 99b–144a | Bahar Yılmaz, Cumhuriyet Ü.; [teyit edilmeli] | **Tez No 461228**, B. Yılmaz 2017, İzinli. PDF taranmış görüntü, metin katmanı yok. Varak işareti "[108-b]". Tıpkıbasım görülmedi.<br>Aynı nüshanın diğer tezleri (Cumhuriyet, ikisi de İzinli):<br>• **461223**: E. Yazıcı 2017, 1b–54b<br>• **504823**: T. Yiğit 2018, 55a–99a<br>Böylece 1b–144a arası tamamlanıyor.<br>Not: 190414 (K. Paksoy, Erciyes 2006) Konya Mevlânâ Müzesi 2254; başka bir yazma. | DOĞRULANDI |
| Esad Efendi 3424, vr. 91b–126a | Mecmû'a-i Kasâ'id, Cumhuriyet Ü. | **Tez No 415750**, S. Özveren 2015, İzinli.<br>Mecmua 1039/1629 tarihli; Nakîb-zâde Ni'metî derlemiş ve yazmış; nesih. Her kasidenin başında varak veriliyor ("92ᵃ"). Tıpkıbasım yok.<br>Nüshanın geri kalanı da okunmuş (hepsi İzinli):<br>• 770107: 11a–52a<br>• 415749: 52a–91a<br>• 549573: 126b–165a<br>• 461227: 165b–222a<br>• 423351: 261b–299a<br>• 423352: 299b–337a | DOĞRULANDI (genişletildi) |
| Hamidiye 1186, vr. 50b–120a | Mecmû'a-i Eş'âr, Marmara Ü. | **Tez No 283979**, C. Açıkgöz 2012, İzinli.<br>Mecmuayı Îsâ-zâde Abdullah 1135/1723'te yazmış; talik. Varak dipnotta ("H:50b", 559 işaret). Yalnız birkaç örnek resim var (PDF s. 251–253).<br>Diğer parçalar (hepsi İzinli):<br>• 277539: 1b–50a<br>• 914499: 120b–157a<br>• 942177: 157b–195b | DOĞRULANDI (hat: talik) |
| İzmir 439, Terceme-i Tezkiretü'l-Kehhâlîn | Ana nüsha İzmir 439. | **Tez No 340295**, Y. Kulaç, Abant İzzet Baysal 2012, İzinli. Esas nüsha Süleymaniye İzmir 439, karşılaştırma nüshası Yazma Bağışlar 815. | DOĞRULANDI |
| Ali Emîrî Tarih 396, Zafer-nâme-i Ali Paşa | Tek nüsha, YL. | **Tez No 219832**, H. Üzümcü, Afyon Kocatepe 2008, İzinli.<br>Tek nüsha; nesih, 80 vr. Varak ayrı satırda ("23-a"). Bazı beyitler Arap harfiyle de verilmiş.<br>Yöntem bölümü tıpkıbasım vaat ediyor, ama **YÖK PDF'inde tıpkıbasım yok**. | DOĞRULANDI (tıpkıbasım PDF'te yok) |
| Ali Emîrî Tarih 206 (vr. 1a–143b) | Ahmed Bahaüddin Efendi Tarihi, Marmara. | **Tez No 354103**, İ. Keskin, Marmara 2013, İzinli. Tez "AEtrh 206"yı kullanıyor, Esad Efendi 2403 ile karşılaştırarak. Eser Cizyedarzâde Ahmed Bahaüddin'in tarihi; bu, portaldaki "Târîh-i Cizyedâr: Gazavât-ı Yusuf Paşa" başlığıyla uyumlu.<br>Ayrıca 127926 var (F. Dilekçi, Uludağ 2003), ama izinsiz. | DOĞRULANDI |
| Ali Emîrî Manzum 554 | Mecmua, FSM. | FSM 2022, iki tez, ikisi de İzinli:<br>• **726003**: S. Çakır, s. 1–77<br>• **725987**: Y. Işkın, s. 78–156 | DOĞRULANDI |
| Konya Bölge YEK 8358 | Mecmua, Afyon Kocatepe. | Afyon Kocatepe 2019, iki tez, ikisi de İzinli:<br>• **548746**: G. Bulut, s. 1–183<br>• **572479**: A. Yılmaz, s. 184–352 | DOĞRULANDI |
| Kısasü'l-Enbiya (63b–127a), Konya, demirbaş yok | Selçuk YL 2022, tıpkıbasım var. | **Tez No 760700**, M. Hatipoğlu, Selçuk 2022, İzinli. Nüsha **Konya Koyunoğlu Müzesi ve Kütüphanesi, arşiv no 13765**: 1528'de İsmail b. Hamza istinsah etmiş, 259 vr. Tezde tıpkıbasım var. | DÜZELTİLDİ (demirbaş bulundu) |
| 06 Mil Yz A 4277/2, Resmî-i Kayserî Seyahatnamesi | vr. 145a–214a okunmuş. | **Tez No 731448**, H. Yavuz, Muğla 2022, İzinli. Milli Ktp. 06 Mil Yz A 4277/2, 145a–214a. (M.Y. Ertaş'ın 2020 tarihli kitap neşri de var.) | DOĞRULANDI |
| Esad Efendi 3375 | Münşeat; dili ve okuma biçimi [teyit edilmeli]. | **Tez No 868714**, Z. Karagülle, Marmara 2024, İzinli. 177 vr., çoğunlukla nesih, Osmanlı Türkçesi. Varak işareti [82b], 376 adet. Tıpkıbasım yok. | DOĞRULANDI |
| Esad Efendi 3301 | Münşeat; [teyit edilmeli]. | **Tez No 726190**, Ş.O. Kaplan, OMÜ 2022, İzinli. Ta'lik, 21 satır. 137 varaktan yalnız ilk 97'si okunmuş; Arapça/Farsça kısım dışarıda. Varak işareti [49b]. Örnek resimler PDF s. 191–194'te. | DÜZELTİLDİ (kısmi okuma, hat talik) |
| Peçevî tez dizisi (Marmara) | Bağdat Köşkü 206'yı esas alıyor, Nuruosmaniye 3090'ı değil. | Hepsi Marmara tezi ve hepsi TSMK Bağdat Köşkü 206'ya dayanıyor (B = Revan 1115, C = Veliyüddin 2353). Tıpkıbasım bölümleri var. **Nuruosmaniye 3090'ı kullanan tez yok.**<br>İzinli olanlar: 149114 (1b–20b), 209871 (46b–80a), 209705 (80b–114a), 227319 (184b–218a), 209727 (250b–284a), 209686 (284b–318a), 209751 (317b–351a), 209744 (355b–393a)<br>İzinsiz olanlar: 148652 (21a–40a), 158728 (150b–184a) | DOĞRULANDI |
| Târîh-i Nişancı, Özdemir doktora 2018; HBA 459 mu 479 mu; esas nüsha mı? | Bilinmiyor. | **Tez No 531722**, Rukiye Özdemir, Atatürk Ü. Doktora 2018, İzinli, 874 s.<br>**Esas nüsha Berlin Staatsbibliothek Ms.or.fol.4153** (976/1568, nesih). Karşılaştırma nüshaları: BnF Turc 96, Berlin Ms.or.oct.3369 ve 1290 baskısı.<br>**HBA numarası 459** ("Hacı Beşir Ağa Nr. 00459"): Târîh-i Müntehabü'l-Fehmi'l-akrâb, 153 vr., 17 satır, ta'lik, 981/1573. **Neşirde kullanılmamış.**<br>Metindeki [2ᵃ] işaretleri (yaklaşık 288) Berlin nüshasına göre. Tıpkıbasım yok. Baskılar 1279/1862 ve 1290/1873. | DÜZELTİLDİ (459 doğru; HBA esas nüsha değil, varaklar HBA 459'a uymaz) |
| Atıf Efendi 2086 = Nev'îzâde Atâyî Divanı ana nüshası | silo.tips'e dayanıyor. | **Tez No 36274**, Saadet Karaköse, İnönü Doktora 1994, İzinli; taranmış PDF.<br>Kısaltmalar sayfası şöyle: "A: Atıf Efendi No: 2086; B: Veliyyüddin 137/1; C: İÜ 35/5 (yk. 231–320); D: TSMK Ahmet III 2650/5; E: Hamidiye 1080/5 (yk. 250–349)". Yani tez Atıf Efendi 2086'yı gerçekten A nüshası yapıyor.<br>**Ama portal Atıf Efendi 2086'yı Şeyhülislam İsmail Divanı olarak kaydediyor.** Çelişki çözülmedi: mecmua olabilir ya da katalog hatası olabilir. Yedek aday Hamidiye 1080/5. | DÜZELTİLDİ (çelişki kayıtlı; portalda görüntüye bakılmalı) |
| Heşt Bihişt: Esad Efendi 2197 ("2199 diye de geçiyor") veya Nuruosmaniye 3209; esas nüsha doğrulanmadı. | — | **Tez No 801873**, M. Koç, Kırıkkale Doktora 2022, İzinli, 775 s.<br>V–VI. ketîbelerin **Arap harfli Farsça tenkitli metni** var (yaklaşık 370 bin Arap harfi). Varak işareti [261b].<br>**Esas nüsha Nuruosmaniye 3209 (N):** 919/1513-4, A tipi, kısmen müellif hattı, 636 vr., 26 satır, iki el. Ketîbe V N'de 213b–263b'de.<br>Farklar dipnotta Esad Efendi 2199'dan (E) veriliyor: B tipi, talik, 373 vr., müsvedde; 2198 onun ikinci cildi.<br>**Esad Efendi 2197 ayrı bir nüsha** (İran'da 2017'de çıkan 2 ciltlik tıpkıbasım bunu kullanıyor). "2199 diye de geçiyor" ifadesi yanlış.<br>Başka tezler: 214461 (V. Genç, MSGSÜ 2007, tercüme), 94060 (O. Başaran, Atatürk Doktora 2000, Hâtime) | DÜZELTİLDİ |
| Ek konu: Hukuk-ı Düvel (Seydişehrî) | Basılı kitap var; dijital kopya yok. | YÖK'te Hukuk-ı Düvel ders notu ya da kitabı üzerine tez yok. Seydişehrî üzerine başka konularda tezler var. | BULUNAMADI |
| Ek konu: Ali Fâik Seyahatnâmesi, 06 Mil Yz B 477 | Kimlik tespit edilemedi. | "Ali Fâik", "Seyahatnâme" ve "B 477" aramaları sonuç vermedi. | BULUNAMADI |
| Ek konu: avârız defteri, Kocaeli (Yazma Bağışlar 189) | Hiçbir kaynakta yok. | Kocaeli avârız tezi yok. Çıkan iki tez ilgisiz: İzmit temettuat (148377) ve Sadaret İzmit (874554). | BULUNAMADI |
| Ek konu: Terceme-i Târîh-i Taberî, Nuruosmaniye 3140 | Baskılar var; birden çok tercüme var. | Bandırma Onyedi Eylül'de iki tez, ikisi de İzinli:<br>• **897565**: Ö. Ayaz 2024, 1a–50b<br>• **997334**: R. Yüksel 2026, 101a–150b<br>Esas nüsha **Nuruosmaniye 3157**; karşılaştırma nüshaları Nuruosmaniye 3139 ve Ayasofya 3150. İkisinde de tıpkıbasım ve sayfa/satır numaraları var. **Nuruosmaniye 3140 kullanılmamış.** | BULUNAMADI (3140 için); başka nüsha üzerine tez var |
| Ek konu: Gülşenî Farsça Divanı (Fatih 3866) | — | Bulunan iki tez de Türkçe divan üzerine:<br>• **670984**: M. Avçin, Eskişehir Osmangazi Doktora 2021, İzinli; 3 nüsha<br>• **71882**: M. Akay, Selçuk Doktora 1998, İzinli; "İbrahim Gülşeni'nin Divanı", büyük olasılıkla Türkçe divan<br>Farsça divan ya da Fatih 3866 üzerine tez yok. | BULUNAMADI |

## 2. DergiPark

| Kalem | Rapordaki iddia | Doğrulanan (URL) | Durum |
|---|---|---|---|
| Pazan 2023, Peçevî nüshaları; "Nuruosmaniye 3090/3091 (okunuşu bozuk)" | Zenodo'ya dayanıyor. | Kadim 6 (2023), s. 49–75, DOI 10.54462/kadim.1329995: https://dergipark.org.tr/tr/download/article-file/3275190<br>Bozuk okumanın sebebi, dipnot numaralarının demirbaşa yapışması. Nuruosmaniye'de **dört ayrı nüsha** var: **3062, 3090, 3091, 3092**.<br>**Nuruosmaniye 3090**: 288 vr., metin 1b–288a, tam (926–1049/1520–1640), istinsah 4 Cemâziyelevvel 1108 / 29 Kasım 1696. | DÜZELTİLDİ |
| Ragıp Paşa 981 | Raporda "atıf var". | Pazan'da listede var: 276 vr., Peçevî metni 1b–254b, ardından Belgradî Mustafa b. Ahmed'in zeyli (254b/8–276a). **Portalda Peçevî kaydı yok** (önceki tur). Katalog kaydı farklı başlıkta olabilir. | DOĞRULANDI (portalla çelişki kayıtlı) |
| 1283 baskısının hangi yazmadan dizildiği | Bilinmiyor. | Pazan baskıyı Matbaa-i Âmire 1281–1283, 2 cilt olarak veriyor ve "bir ya da birkaç tam nüshadan" dizildiğini yazıyor. Kaynak nüsha tespit edilmemiş. Toplam 83 nüsha, 48'i karşılaştırılmış. | DOĞRULANDI (bilinmiyor) |
| Rukiye Özdemir 2019: HBA 459 mı 479 mu | Bir listede 479. | Özdemir & Aydın 2019, "Osmanlı tarih yazıcılığında muhtasar umumi tarihler üzerine", Anasay: https://dergipark.org.tr/tr/download/article-file/660062<br>Makalede HBA numarası geçmiyor. **459** Özdemir'in doktora tezinden doğrulandı (Tez No 531722). | DÜZELTİLDİ (459) |
| Hasan Hüsnü Paşa 6480 tahkiki | 8b'den itibaren tek nüsha; link article-file/5223576. | **Rapordaki link yanlış**: 5223576 bambaşka bir makale (R. Işık, Devvânî "Fâu'l-Fasîha", Mütefekkir 2026).<br>Doğru makale: Mustafa Özel, "Mustafa Rüşdî'nin Nahl Sûresi 90. Âyetin Tefsirinin Tahkiki", Tahkik dergisi 2019: https://dergipark.org.tr/tr/download/article-file/957256<br>Arapça risale, **tek nüsha**, Süleymaniye Hasan Hüsnü Paşa 6480, vr. 8b–13b (yaklaşık 6 varak), 17 satır, 1263/1846-47, "oldukça okunaklı".<br>Kısa bir metin. PDF'ten çıkan Arapça metin font kodlaması yüzünden bozuk, elle düzeltme ister. | DÜZELTİLDİ (link) / DOĞRULANDI (künye) |
| Atebetü'l-Hakâyık nüshası ("muhtemelen Leiden") | [teyit edilmeli] | Tanıtım yazısı: https://dergipark.org.tr/en/download/article-file/1150242<br>**Esas nüsha Groningen Üniversite Kütüphanesi HS 474, vr. 9a–32b** (yaklaşık 1396-97); Leiden değil.<br>Tıpkıbasım bölümü (s. 231–468) dört nüsha veriyor:<br>• Groningen HS 474<br>• Ayasofya 4012 (Semerkand nüshası, Uygur harfli, 1444)<br>• Ayasofya 4757<br>• TSMK Hazine 244<br>Ayasofya nüshaları portalda aranabilir. | DÜZELTİLDİ |

## 3. ekitap.yek.gov.tr

Ürün sayfaları ekitap.yek.gov.tr/urun/…_ID.aspx adresinde. PDF'ler ücretsiz.

| Kalem | Rapordaki iddia | Doğrulanan (ürün / PDF) | Durum |
|---|---|---|---|
| Tıpkıbasım Serisi "en az 14 numara" | Z Dergisi'ne dayanıyor. | Kategori 273'te (Tıpkıbasım Serisi) bugün **12 ürün** var; hepsinin PDF'i ücretsiz:<br>• 539 Acâyibü'l-Mahlûkāt: Nuri Arlasez 128<br>• 540 Târih-i Cülûs-ı Sultân Mustafa: Esad Ef. 2108<br>• 541 Muradî Divanı: Fatih 3874<br>• 542 Kitâbü't-Tedbîrât: Ayasofya 2856<br>• 543 Kitâbü'l-Haşâiş: Ayasofya 3702<br>• 544 Tuhfe-i Murâdî: Ayasofya 3577<br>• 634 Lügat-ı Remzî: matbu, 1305<br>• 686 Kâmûs-ı Osmânî: matbu, 1313/1322<br>• 797 Sahîh-i Buhârî: Murad Molla 577<br>• 833 DLT, 2. baskı: Ali Emîrî Arabî 4189<br>• 897 Rûhu'l-Beyân 2026: Bursa İnebey Genel 12-27<br>• 898 Tercüme-i Şakâ'ik 2026: TSMK Hazine 1263<br>Diğer kategorilerde "Tıpkıbasım" içeren yaklaşık 50 yayın daha var. Metin ya da çeviri de verenlerden öne çıkanlar:<br>• Mir'âtü'l-Fevâid: Ali Emîrî Edebiyat 562<br>• Tercüme-i Hiyel: Ali Emîrî Müteferrik 227<br>• Fezâ'il-i Kuds: Fatih 4446<br>• Hanîf Dîvânı: Hamidiye 1091<br>• Fâtih Dîvânı: Ali Emîrî Manzum 305<br>• Melceü't-Tabbâhîn: Hz. Nasûhî 396<br>• Dânişnâme: Nuruosmaniye 2682<br>• Dürerü's-Sülûk: Ayasofya 2870<br>• Tuhfetü'l-Memlûk: Fatih 3465<br>• Rüya Tabiri: Fatih 5377<br>• El-Kıstâs: Kılıç Ali Paşa 1026<br>• Kitâbü'l-Hadâ'ik: Ayasofya 2415<br>• Miftâhu'l-Gayb: Ayasofya 1930<br>• Ahlâk-ı Muhsinî: Ayasofya 2829 | DÜZELTİLDİ (serinin sitedeki listesi 12) |
| Muradî Divanı = Fatih 3874 | [teyit edilmeli] | Ürün 541; künyede "Süleymaniye YEK, Fatih, No. 3874". | DOĞRULANDI |
| DLT = Ali Emîrî Arabî 4189 | [teyit edilmeli] | Ürün 833; künyede "Millet YEK, Ali Emîrî Arabî, No. 4189". | DOĞRULANDI |
| Tahrîru Usûli'l-Hendese (Feyzullah 1359), "yalnızca görüntü" | — | Ürünler 767 ve 867; Feyzullah Ef. 1359. Yayın türü sitede "İnceleme – Çeviri" olarak geçiyor, yani çeviri de var. | DÜZELTİLDİ (tür) |
| Beyânu'l-Hakâik (Kılıç Ali Paşa 834) | Dizinli. | Ürün 610, "İnceleme – Dizin – Tıpkıbasım". | DOĞRULANDI |
| Muhibbî Dîvânı (Kendi Hattıyla), demirbaş yok | [teyit edilmeli] | Ürün 558, haz. Orhan Yavuz 2014. PDF 9c10b942… (174 MB, 608 s.).<br>Künyede **Topkapı Sarayı Müzesi Ktp., Hazine 1132** yazıyor. Birkaç beyit dışında esas nüsha bu.<br>**Tıpkıbasım PDF'in içinde** (PDF s. 366–609, yaklaşık 253 görüntü sayfası, [60a] gibi etiketli). Çeviriyazıda varak, şiir başlığının sağ kenarında veriliyor ("3b"). | DÜZELTİLDİ (demirbaş bulundu) |
| Yârî Dîvânı: Ali Emîrî Manzum 514 mü Farsça 443 mü? Tıpkıbasımlı. | [teyit edilmeli] | Ürün 555, haz. N. Karayazı 2013. PDF 09c3961f… (9.3 MB, 1088 s.).<br>Ürün sayfası "Ali Emîrî Tarih 822" diyor; bu yanlış ve başka bir üründen kopyalanmış gibi görünüyor.<br>PDF künyesinde **Millet Ali Emîrî Manzum 514** var: bilinen tek nüsha, 193 vr., iki sütun, yaklaşık 19 satır, talik, başı eksik, müstensih ve tarih yok.<br>**Ali Emîrî Farsça 443 ayrı bir eser**: 39 varaklık talik Dîvânçe.<br>**PDF'te tıpkıbasım görüntüsü yok.** Varak dipnotta ("M 1: 3b–4b"), dîbâcede [2b]. | DÜZELTİLDİ |
| Kısas-ı Enbiyâ: İÜ TY 1417, tıpkıbasım bu mu? | [teyit edilmeli] | Ürün 554, haz. A. Karataş 2013. PDF 9596bd5d… (6.6 MB, 808 s.).<br>Künyede İÜ Nadir TY 1417 var, ama **esas nüsha British Library Or. 12173** (993/1585). Metin iki nüshanın varağını da veriyor: "[102b BL]" ve "[74a İÜ]".<br>**PDF'te tıpkıbasım yok.** Varak işaretleri olduğu için İÜ TY 1417 görüntüsüyle de eşleştirilebilir. | DÜZELTİLDİ |
| Leylâ vü Mecnûn (Hamdullah Hamdî), nüsha bulunamadı; PDF 9c2ca074… | [teyit edilmeli] | Ürün 722, haz. G. Doğan Averbek 2020.<br>**Esas nüsha ŞH = Berlin Staatsbibliothek Hs. or. 8168**, Şeyh Hamdullah hattı, harekeli. ŞH bozuk olduğu yerlerde Süleymaniye Ayasofya 3901/2 (SK), ardından BN2 kullanılmış. "Varyantlara işaret edilmemiştir." Varak işareti [59a].<br>**Tam PDF: 6738de14…** (49 MB, 608 s., tıpkıbasım dahil). Rapordaki 9c2ca074… ise aynı kitabın tıpkıbasımsız 355 sayfalık sürümü. | DÜZELTİLDİ |
| Fusûs şerhi (Konuk), demirbaş bulunamadı | [teyit edilmeli] | Tıpkıbasım: ürün 662 (2017), **Konya Mevlânâ Müzesi Ktp. 3853–3880**; iki PDF (84 MB + 101 MB, indirilmedi).<br>Çeviriyazı: ürün 827, 2. baskı 2024. Cilt 1 = 3853–3867 (14 defter), cilt 2 = 3868–3880 (13 defter). PDF'ler 99302a00… ve f8e17ce8….<br>**Çeviriyazıda defter/sayfa işareti yok.** Fusûs metni ve âyetler Arap harfiyle dizilmiş. Hat bu turda görülmedi; rik'a tahmini hâlâ doğrulanmadı. | DÜZELTİLDİ (demirbaş) / el türü açık |
| Atebetü'l-Hakâyık (Çakmak 2019) | ekitap'ta var. | Ürün 667'nin sayfası artık 404 veriyor; PDF linki yok. Nüsha bilgisi için 2. bölüme bakın (Groningen HS 474). | DÜZELTİLDİ (ekitap'ta erişilemiyor) |

## 4. Devlet Arşivleri ve İstanbul Kadı Sicilleri

| Kalem | Rapordaki iddia | Doğrulanan (URL) | Durum |
|---|---|---|---|
| 6 numaralı Mühimme PDF'i | Çalışıp çalışmadığı bilinmiyor. | …/osmanli-arsivi-yayinlar/6%20NUMARALI%20M%C3%9CH%C4%B0MME.pdf iniyor (30.7 MB, 973 s.).<br>Yayın Nu 28, Dizi III, 1995, "Özet–Transkripsiyon ve İndeks", **Cilt I**. Metin katmanı var. **Tıpkıbasım yok**: görüntü yok, ayrı cilt. | DOĞRULANDI (iniyor) / tıpkıbasım PDF'te yok |
| 12 numaralı Mühimme PDF'i | — | …/12_nolu_muhimme_1.pdf iniyor (2.85 MB, 459 s.). Yayın Nu 33, Dizi IV, 1996, Cilt I, "Özet–Transkripsiyon ve İndeks". **Tıpkıbasım yok**; tıpkıbasım 3. cilt ve PDF'i yok. | DOĞRULANDI / tıpkıbasım PDF'te yok |
| 82 numaralı Mühimme PDF'i | — | https://www.devletarsivleri.gov.tr/cdn?fileId=73 iniyor (1.96 MB, 361 s.).<br>Yayın Nu 47, Dizi VI, 2000. Kapakta "Özet–Transkripsiyon–İndeks **ve Tıpkıbasım**" yazıyor ve içindekilerde "TIPKIBASIM" var, ama **PDF indeksle bitiyor; tıpkıbasım sayfaları çıkarılmış** (görüntü yok). | DÜZELTİLDİ (tıpkıbasım PDF'te yok) |
| 83 numaralı Mühimme PDF'i | — | …/83_NOLU%20M%C3%9CH%C4%B0MME.pdf iniyor (0.87 MB, 163 s.). Yayın Nu 54, Dizi VII, 2001. Sunuşta "daha sonra da defterin Tıpkıbasımı yer almıştır" deniyor, ama **PDF indeksle bitiyor; görüntü yok.** | DÜZELTİLDİ (tıpkıbasım PDF'te yok) |
| 85 numaralı Mühimme PDF'i | — | …/85%20NOLU%20M%C3%9CH%C4%B0MME.pdf iniyor (3.3 MB, 605 s.). Yayın Nu 60, Dizi VIII, 2002, "Özet–Transkripsiyon–İndeks" (tıpkıbasım ayrı 2. cilt). PDF'te görüntü yok. Önsöze göre sekiz defter tıpkıbasımlarıyla birlikte 20 cilt. | DOĞRULANDI / tıpkıbasım PDF'te yok |
| Mühimme: "sayfa–hüküm–okuma yarı otomatik bağlanır" | — | Beş PDF'in hepsi **yalnızca metin**: hüküm numaralı özet ve transkripsiyon, artı indeks. Divanî görüntüsü için defterin aslı ya da basılı tıpkıbasım cildi (Devlet Arşivleri / kütüphane) ayrıca gerekiyor. Hüküm numarası eşleştirme için yeterli, ama görüntü kaynağı bu PDF'ler değil. | DÜZELTİLDİ |
| İSAM İstanbul Kadı Sicilleri, 40 cilt, okuma ve tıpkıbasım, internette ücretsiz | İSAM sayfasına dayanıyor. | İSAM sayfası (https://www.isam.org.tr/en/publication/istanbul-qadi-registers-1-40-en-2): 40 defter seçilmiş, Türkçeye aktarılmış, "facsimiles have been added to every volume", "available on internet free of charge".<br>kadisicilleri.org'da bugün **100 defter** var: İSAM'ın 40 defteri (yıldızlı) ve İBB Kültür A.Ş.–Medipol'ün 60 defteri (1557–1911, 2019). | DOĞRULANDI (genişledi: 100 defter) |
| kadisicilleri.org: kayıt bazında arama, şifresiz PDF | ?blm=kullanim sayfasına dayanıyor. | Kullanım kılavuzu sayfası: "Oluşturulan PDF'lerde hiçbir kısıtlamaya (şifre, kopyalama engeli, yazdırma engeli vb.) gidilmemiştir."<br>Defter sayfası (https://www.kadisicilleri.org/?blm=yayin&nerede=usk002 örneği) şunları veriyor:<br>• jenerik, içindekiler ve dizin PDF'leri<br>• **"Tüm metni indir"**: …/veri/gorselx/bsmtm/usk002.zip (6.7 MB). İçindeki tek PDF basılı cildin **metin kısmı** (486 s., görüntü yok). Kayıtlar "[1a-1]" biçiminde, yani varak + kayıt no ile işaretli. Arapça kayıtlar Latin harfle.<br>• **Aslın görüntüleri ayrı**: varak seçilince …/veri/gorselx/orj/usk002/usk002oNNN.pdf açılıyor. Her biri yaklaşık 3 MB, bir açılış (iki sayfa) gösteriyor. Toplu indirme yok. | DOĞRULANDI (görüntü ayrı, açılış bazında) |
| Kullanım izni | "Açık bir kullanım izni beyanı görülmedi." | https://www.kadisicilleri.org/kullanim_sartlari.pdf, madde 6: içerik (metin, fotoğraf, görüntü vb.) İSAM'a ve lisans verenlere ait. İSAM'ın açık ve yazılı izni olmadan çoğaltma, işleme, yayma, internette yayımlama vb. **yasak**; "kaynak gösterilse dahi izin alınmadan kullanılamaz" (FSEK m. 36 saklı).<br>Yani veri setinde kullanmak için **İSAM'dan yazılı izin şart**.<br>Devlet Arşivleri PDF'lerinde ayrı bir lisans beyanı görülmedi. | DÜZELTİLDİ (açık yasak + yazılı izin şartı var) |

---

### Kısa sonuç

- **En sağlam yeni bulgular:**
  - Târîh-i Nişancı neşrinin esas nüshası Berlin'de; HBA 459 neşirde kullanılmamış.
  - Heşt Bihişt tezinde Arap harfli Farsça metin var, esas nüsha Nuruosmaniye 3209.
  - Muhibbî = TSMK Hazine 1132; tıpkıbasım PDF'in içinde.
  - Leylâ vü Mecnûn = Berlin Hs. or. 8168; tıpkıbasımlı PDF 6738de14….
  - Atebe = Groningen HS 474.
  - Hasan Hüsnü Paşa 6480 makalesinin doğru linki article-file/957256.
- **Raporun düzeltilmesi gereken iddiaları:**
  - Balıkesir 1457 tezindeki "eski harf" kısmı tıpkıbasım; dizilmiş Arap harfli metin değil.
  - Mühimme PDF'lerinin hiçbirinde tıpkıbasım yok.
  - kadisicilleri.org içeriği izinsiz kullanılamaz.
  - Esad Ef. 2197 ile 2199 ayrı nüshalar.
  - Yârî ve Kısas PDF'lerinde tıpkıbasım yok.
- **Açık kalanlar:**
  - Atıf Efendi 2086 (Atâyî mi, Şeyhülislam İsmail mi?)
  - Ragıp Paşa 981'in portal kaydı
  - Fusûs'un hattı
  - Hukuk-ı Düvel, 06 Mil Yz B 477, Yazma Bağışlar 189 ve Gülşenî Farsça divanı için kaynak yok
