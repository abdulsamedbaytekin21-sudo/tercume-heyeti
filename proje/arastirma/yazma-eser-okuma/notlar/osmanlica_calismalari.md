# Osmanlı Türkçesi OCR/HTR: önceki çalışmalar ve yerel yazma eser okuma aracı için yeniden kullanılabilirlik (Aralık 2026 itibarıyla)

Yöntem notu: huggingface.co, transkribus.org, arxiv.org ve isam.org.tr bu ortamda doğrudan açılamadı (DNS/ağ izni yok). Bu sitelerdeki bilgiler arama motoru özetlerinden alındı. Model kartlarındaki rakamlar, özellikle Azra ve Transkribus için, yayımlayanın kendi bildirdiği değerlerdir. GitHub sayfaları doğrudan okundu. Farklı çalışmalardaki CER değerleri farklı test setleri, normalizasyon ve sözlük ayarlarıyla ölçüldü; birbirleriyle doğrudan karşılaştırılamaz.

## 1. Akademik projeler ve makaleler (Osmanlıca matbu ve el yazısı tanıma)

### Takeaway
Osmanlıca metin tanıma çalışmaları 1990'lardan beri var, ama ciddi ilerleme 2020 sonrasında geldi. Matbu nesihte CER %2–7 düzeyine ulaşan çalışmalar (AKİS/Sabancı, Osmanlica.com, Digital Ottoman Corpora) mevcut. El yazısında (rika, talik, divani) sonuçlar hâlâ zayıf: farklı kaynaktan, görülmemiş belgelerde CER %20–35 civarında. Siyakat için yayımlanmış bir tanıma çalışması bulunamadı.

### Cited Findings
**Erken dönem çalışmalar**
- Öztürk, Güneş ve Özbay, "Multifont Ottoman character recognition", ICECS 2000. Matbu ve çok fontlu karakter tanıma üzerine. Literatürde Osmanlıca çalışmalarının 1990'lara uzandığı belirtiliyor. — [Springer: Printed Ottoman text recognition using synthetic data… (atıf listesi)](https://link.springer.com/article/10.1007/s10032-023-00436-9); [ACM DL](https://dl.acm.org/doi/abs/10.1007/s10032-023-00436-9)
- Aydemir, Aydın, Kaya, Karlıağa ve Demir, "TÜBİTAK Turkish–Ottoman Handwritten Recognition System", SIU 2014. HMM ve RNN kullanıyor; 169.148 Osmanlıca kelime görüntüsünden çıkarılan 9 öznitelikle eğitilmiş. — [ResearchGate](https://www.researchgate.net/publication/271430278_Tubitak_Turkish_-_Ottoman_handwritten_recognition_system)

**AKİS (Sabancı Üniversitesi, Berrin Yanıkoğlu ve ekibi; Viyana DH-Ottoman işbirliği)**
- Workshop bildirisi: Yanıkoğlu, Kuru, Bilgin Taşdemir, Akcan, Kızılırmak ve Öncel, "Akis: Transcription of Ottoman-Turkish Texts Using Deep Learning", Digital Humanities and Ottoman Studies Workshop, Viyana Üniversitesi, 7–9 Temmuz 2022. Yaklaşık 700 sayfalık bir derlemden yaklaşık 10.000 satır görüntüsüyle eğitilmiş; testte CER %7,17. Hem matbu nesih hem el yazması hedefleniyor. — [Bildiri PDF (univie)](https://dh-ottoman.univie.ac.at/fileadmin/user_upload/k_dh_ottoman/DH-Akis.pdf); [Academia.edu](https://www.academia.edu/102035629/Yan%C4%B1ko%C4%9Flu_B_Kuru_M_Bilgin_Ta%C5%9Fdemir_E_F_Akcan_A_K%C4%B1z%C4%B1l%C4%B1rmak_F_%C3%96ncel_F_Akis_Transcription_of_Ottoman_Turkish_Texts_Using_Deep_Learning_Digital_Humanities_and_Ottoman_Studies_Workshop_7_9_July_2022_University_of_Vienna)
- Dergi versiyonu, "Transcription of Ottoman Machine-Print Documents": 1,4 bin örneklik test setinde, test transkripsiyonları sözlük olarak kullanıldığında CER %2,25 / WER %6,42. Genel bir Osmanlı dönemi sözlüğüyle CER %3,68 / WER %16,61. — [ResearchGate](https://www.researchgate.net/publication/366312935_Transcription_of_Ottoman_Machine-Print_Documents); [ResearchSquare preprint](https://assets-eu.researchsquare.com/files/rs-2273629/v1_covered.pdf?c=1679310899)
- "Automatic Transcription of Ottoman Documents Using Deep Learning", IWDAS/ICDAR 2024 workshop (Springer LNCS). 260 bin kelimelik sözlükle, 6.828 satırlık testte CER %6,59 / WER %28,46. Veri seti GitHub'da açık: verimsu/Akis-Ottoman-Dataset. — [Springer](https://link.springer.com/chapter/10.1007/978-3-031-70442-0_26); [GitHub dataset](https://github.com/verimsu/Akis-Ottoman-Dataset)
- Resmî olduğu doğrulanamayan bir depo (ertugd/akis-code-v1), kitap-ayrık (book-disjoint) test bölmesinde en iyi TrOCR tabanlı kurulum için yaklaşık %20 CER bildiriyor. Depo, açık rastgele bölmenin performansı olduğundan iyi gösterdiğini not ediyor. — [GitHub ertugd/akis-code-v1](https://github.com/ertugd/akis-code-v1) (arama özeti; doğrudan okunmadı)
- Arama listelerinde "Akis-Ottoman-Dataset" HF sürümü için Apache-2.0 lisanslı 8.036 satır görüntüsü bildiriliyor (OttomanNLP). Doğrudan doğrulanamadı. — [arama özeti; HF OttomanNLP](https://huggingface.co/OttomanNLP)

**Osmanlica.com (İshak Dölek ve Atakan Kurt, İstanbul Üniversitesi-Cerrahpaşa; doktora projesi, TÜBİTAK 1512 desteği)**
- "Ottoman OCR: Printed Naskh Font" makalesi. CRNN tabanlı OCR; ham karakter doğruluğu %88,64, normalize %95,92, birleşik %97,18, kelime doğruluğu %58. Türkçe bir özette hibrit model için %88,86 ham karakter doğruluğu geçiyor; sürüme göre değişiyor. Test verisi ve ground truth osmanlica.com/test adresinde paylaşılmış. — [ResearchGate](https://www.researchgate.net/publication/354975354_Ottoman_OCR_Printed_Naskh_Font); [DergiPark](https://dergipark.org.tr/tr/download/article-file/2171923)
- Sistem üç aşamalı: OCR, alfabe çevirisi (Osmanlıca→Latin) ve dil çevirisi. Alfabe çevirisi 7.500 kelimelik testte %98 kelime doğruluğu bildiriyor. OCR yalnızca matbu nesih için sunuluyor. — [DergiPark – Osmanlıca-Türkçe Uçtan Uca Aktarım Sistemi](https://dergipark.org.tr/en/download/article-file/4301287); [JOINSSR – Osmanlıcadan Türkçeye Uçtan Uca Aktarım](https://dergipark.org.tr/en/pub/joinssr/issue/70714/1052652); [osmanlica.com](https://osmanlica.com/)
- Basın: matbu Osmanlıcada %96 doğruluk (21 sayfalık nesih testi); ekibin rika üzerinde çalıştığı belirtilmiş. Haber birkaç yıllık. — [DHA](https://www.dha.com.tr/egitim/osmanli-arsiv-ve-kaynaklarina-yapay-zeka-destekli-cozum-gelistirildi-2171766); [TRT Haber](https://www.trthaber.com/haber/bilim-teknoloji/osmanli-arsiv-ve-kaynaklarina-yapay-zeka-destekli-cozum-728350.html)
- Sentetik veri ve augmentasyonla matbu Osmanlıca tanıma, IJDAR 2023: "Printed Ottoman text recognition using synthetic data and data augmentation". Yazar listesi bu araştırmada doğrulanmadı. — [Springer IJDAR](https://link.springer.com/article/10.1007/s10032-023-00436-9)

**Digital Ottoman Corpora (Süphan Kırmızıaltın ve ekibi) ve Transkribus**
- "Automated Transcription of Non-Latin Script Periodicals: A Case Study in the Ottoman Turkish Print Archive" (arXiv 2011.01139). Transkribus ile Osmanlıca süreli yayınlar üzerine. — [arXiv](https://arxiv.org/pdf/2011.01139)
- OttomanTurkish_Print_1 (Transkribus ID 52502): 6 adet 19. yy sonu–20. yy başı süreli yayın ve bir sözlükle eğitilmiş. 386 sayfa, 23.758 satır; doğrulama CER'i %7,2 (bazı kaynaklarda %7,20/%7,21). OttomanTurkish_Print_v2 (ID 57485): doğrulama CER'i %7,6. — [Transkribus Print_1](https://www.transkribus.org/models/ottoman-turkish-print); [Transkribus Print_v2](https://www.transkribus.org/models/ottomanturkish-print-v2); [DOC HTR sayfası](https://www.digitalottomancorpora.org/htr); [Transkribus blog](https://blog.transkribus.org/en/transforming-ottoman-turkish-texts-with-suphan-kirmizialtin)
- OttomanTurkish_generic (Transkribus): el yazısı eğitim verisi ağırlıkla Mecmua şiir derlemesi, Keşfî'nin şiirleri ve QHoD projesindeki Osmanlı askerî yazışmaları. 789 sayfa, 25.480 satır, 201.096 kelime. — [Transkribus model sayfası](https://www.transkribus.org/models/ottoman-turkish-generic) (arama özeti)
- Ottoman Fatwa Manuscript (Transkribus ID 169801): 72 sayfa / 2.888 satır; doğrulama CER'i %5,94. Fetva/fıkıh metinlerine özel. — [Transkribus](https://www.transkribus.org/models/ottoman-fatwa-manuscripts)

**OpenITI / MAKHZAN (Matthew Thomas Miller ve ekibi)**
- OpenITI MAKHZAN: Arapça, Farsça, Osmanlı Türkçesi ve Urduca matbu ve yazma ground-truth veri seti (Journal of Open Humanities Data). Transkripsiyonlar Arap harfli; Osmanlıca satır alt kümesi 3.654 satır olarak listeleniyor; lisans CC BY-NC-SA 4.0. 2026.1.2 sürümü 208 belge (200 yazma ve 8 matbu Urduca yayın) içeriyor, 2026-04-28'de yayımlandı. — [JOHD makale](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.465); [Zenodo 2026.1.2](https://zenodo.org/records/19861912); [PDF](https://reference-global.com/download/article/10.5334/johd.465.pdf)
- OpenITI'nin Kraken için "Ottoman print" temel modeli Zenodo'da CC0 lisansıyla bulunuyor. Aşağıdaki GitHub projeleri bunu temel olarak kullanıyor. — [GitHub YusufByn/htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- "Advances and Limitations in Open Source Arabic-Script OCR: A Case Study" (arXiv 2402.10943), OpenITI ve Kraken'in Arap harfli OCR deneyimi. — [arXiv](https://arxiv.org/pdf/2402.10943)
- "A Free Lunch? Adapting PP-OCRv6 for Historical Text…" (arXiv 2609.20064). MAKHZAN'ın Türkçe/Osmanlıca alt kümelerinde Kraken CRNN ile PP-OCRv6'yı karşılaştırıyor. Osmanlıca CER değerleri doğrulanamadı (sayfa açılamadı, özet bozuk). — [arXiv](https://arxiv.org/pdf/2609.20064)

**Görüntü-dil modelleri (VLM) ve yeni akademik çalışmalar (2025–2026)**
- CHURRO (Stanford, EMNLP 2025): Qwen2.5-VL-3B'den ince ayarlanmış, 3B parametreli açık ağırlıklı tarihî metin tanıma VLM'i. CHURRO-DS 155 derlem ve 99.491 sayfa içeriyor; yazarlar "Osmanlı Türkçesi için ilk açık HTR veri setini" oluşturduklarını belirtiyor (18. yy Osman Ağa el yazmasıyla ilişkilendiriliyor). Normalize Levenshtein benzerliği: matbu %82,3, el yazısı %70,1. — [arXiv 2509.19768](https://arxiv.org/pdf/2509.19768); [GitHub stanford-oval/Churro](https://github.com/stanford-oval/Churro)
- Stanford CS231n 2025 projesi: Osman Ağa veri seti (18. yy Osmanlıca el yazması, 243 sayfa görüntü–metin çifti) üzerinde Gemini 2.0 değerlendirmesi. — [CS231n raporu](https://cs231n.stanford.edu/2025/papers/text_file_840590127-CS231n_final_project%20(2).pdf)
- gusta-bib/ottoman-htr: bir IJDAR makalesinin (satır düzeyinde Osmanlıca HTR) kod ve kayıtları. Qwen2.5-VL-3B (sherif1313'ün Arapça–İngilizce el yazısı modeli) üzerine LoRA ile Azra 1 / Azra 2 varyantları kurulmuş. Kontrol olarak sıfırdan CRNN+CTC, sıfır-atış TrOCR-Arabic. Test setleri: Riqa-157 ve Riqa-112 (Osmanlica.com kaynaklı), MAKHZAN-142, Osman Ağa-201 (CHURRO). Hata analizi ya/kef karışmalarını içeriyor. Model ağırlıkları istek üzerine veriliyor. Kod MIT, veri CC BY-NC-SA 4.0. — [GitHub gusta-bib/ottoman-htr](https://github.com/gusta-bib/ottoman-htr)
- Önceki Azra 1 varyantı, dağılım içi Rika testinde CER 0,208 bildiriyor; Azra 2 dağılım dışı nesih testinde benzer ya da daha iyi. — [arama özeti, Azra model kartı / makale](https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b)
- "From Manuscript to Digital II: Model Training and Benchmarking in Ottoman Turkish OCR": TrOCR, OvisOCR2, CHURRO ve Surya OCR 2'yi Osmanlıca satır tanımada karşılaştırıyor. Ayrıntılar doğrulanmadı. — [Küre Ansiklopedi](https://kureansiklopedi.com/en/detay/from-manuscript-to-digital-ii-model-training-and-b)
- "Benchmarking OCR and Vision-Language Models for Turkish…" (ResearchSquare preprint), Türkçe/Osmanlıca OCR ve VLM kıyası. İçerik doğrulanmadı. — [ResearchSquare](https://assets-eu.researchsquare.com/files/rs-7797886/v1_covered_fc4b87c4-b45f-44a9-ba3e-14cda6f3f3e5.pdf)
- LREC 2026 (Karagöz): IJMES transliterasyonlu metin üzerinde Osmanlıca NER. Makale, HF'de yalnızca 3 Osmanlıca MLM bulunduğunu belirtiyor; OCR çalışması değil. — [ACL Anthology](https://aclanthology.org/2026.lrec-1.281.pdf)
- "Quantifying Cultural-Psychological Constructs in Four Centuries of Ottoman Court Registers" (arXiv 2611.24981), şer'iye sicilleri üzerine. OCR boyutu doğrulanmadı. — [arXiv](https://arxiv.org/pdf/2611.24981)

### Inferences
- Matbu nesih Osmanlıca büyük ölçüde "çözülmüş" sayılabilir: temiz baskıda CER %2–7. El yazısında, özellikle rika ve talikte, dağılım dışı belgelerde CER %20–35 aralığında kalıyor. Bir yazma eser arşivi için tek bir hazır model, kurumun kendi el yazılarında uzman okuması gerekmeden kullanılabilir sonuç vermeyecektir.
- En önemli açık yeniden kullanılabilir kaynaklar şunlar: OpenITI MAKHZAN (Arap harfli GT, Osmanlıca yazma dahil), AKİS veri seti (matbu), OpenITI Kraken Osmanlı matbu temel modeli (CC0) ve CHURRO (açık ağırlıklı VLM).
- Lisans uyarısı: MAKHZAN ve ondan türetilen modeller CC BY-NC-SA 4.0. Ticari olmayan kurumsal arşiv kullanımı için uygun görünüyor, ancak ticari ürünleştirmede engel olabilir.

### Gaps
- Siyakat ve divani için yayımlanmış bir tanıma modeli ya da makale bulunamadı. scriptott'un hedefleri arasında geçiyor (bkz. bölüm 3), ama sonuç yok.
- Boğaziçi, ODTÜ ve İTÜ kaynaklı belirgin bir Osmanlıca HTR projesi aramalarda çıkmadı. YÖK Tez taraması yapılamadı (site erişimi ve arama sonucu yok).
- Leiden, Princeton ve Harvard kaynaklı Osmanlıca OCR/HTR modeli bulunamadı. QHoD verisi Transkribus generic modelinde kullanılmış, ama ayrı bir model yok.
- arXiv 2609.20064'teki Osmanlıca CER değerleri ve IJDAR (gusta-bib) makalesinin başlık sonuçları doğrulanamadı.

## 2. Türkçe kaynaklar, kamu kurumları ve Türkiye Yazma Eserler Kurumu (TÜYEK)

### Takeaway
Türkiye'de Osmanlıca OCR alanındaki en olgun girişim Osmanlica.com (matbu nesih, bulut). İYTE'nin scriptott platformu el yazısı için açık kaynak, topluluk tabanlı model üretmeyi hedefliyor. TÜYEK 2026'da OCR/HTR standartları ve yapay zekâ üzerine çalıştaylar düzenledi ve bir araştırma merkezi kurdu, ama yayımlanmış bir OCR aracı yok.

### Cited Findings
- İYTE Dijital Beşeri Bilimler ve Yapay Zekâ Laboratuvarı'nın scriptott platformu: Osmanlıca el yazısı için topluluk tabanlı, açık kaynak (Apache-2.0) HTR modelleri eğitmeyi amaçlıyor. 8 yazı türü hedefleniyor: rika, nesih, talik, divani, siyakat, matbu, celi, nestalik. Kraken tabanlı otomatik satır segmentasyonu, poligon editörü, satır bazlı gönüllü transkripsiyon ve Latin transliterasyon içeriyor. "Aktif Topluluk Projesi (2026–)". Aynı lab, Osmanlıca kelimelerin kökenini (Türkçe/Arapça/Farsça/Batı) %83,62 doğrulukla sınıflandıran bir karakter-CNN + Zemberek aracı da geliştirmiş. — [dbb.iyte.edu.tr](https://dbb.iyte.edu.tr/); [Projeler sayfası](https://dbb.iyte.edu.tr/projeler.html)
- TÜYEK ve Marmara Üniversitesi dijital beşeri bilimler merkezi, 11 ve 25 Haziran 2026'da Rami Kütüphanesi'nde "Klasik Kaynaklar" çalıştayları düzenledi (envanterden korpusa; OCR/HTR ve metaveri standartları). Ortak rapor Eylül 2026'da yayımlandı. Konuşmalarda daha önce transkribe edilmiş eserlerin OCR ve metin temizliğiyle yeniden sayısallaştırılmasından söz ediliyor; koleksiyon 784 binin üzerinde yazma ve nadir matbu eser. — [Aperta çalıştay raporu](https://aperta.ulakbim.gov.tr/records/303523); [yek.gov.tr rapor PDF](https://www.yek.gov.tr/rapor/Klasik_Kaynaklar_Calistay_Raporu_Toplu_Dagitim.pdf)
- TÜYEK portalında 485 bin yazma ve nadir eser dijital erişime açıldı; indirme için ücretsiz üyelik gerekiyor. — [Karar](https://www.karar.com/kultur-sanat-haberleri/dunyanin-en-buyuk-yazma-eser-portali-485-bin-nadir-eser-dijital-2066098); [Haber7](https://www.haber7.com/kultur/haber/3651939-485-bin-yazma-ve-nadir-matbu-eser-dijital-ortamda)
- 21 Temmuz 2026'da yürürlüğe giren yönetmelikle TÜYEK bünyesinde Araştırma ve Eğitim Merkezi kuruldu. Görevleri arasında restorasyon, dijitalleştirme ve yapay zekâ destekli inceleme ve arşivleme var. 29 Temmuz 2026'da "Yazma Eserlerde Dijitalleşme: Yeni Yaklaşımlar" çalıştayı yapıldı. — [Manşet Haber](https://mansethaber.com/kultur-sanat/tarihi-miras-icin-yeni-seferberlik-uzmanlar-yetistirilecek); [Çanakkale Kalem](https://www.canakkalekalem.com/turkiye-yazma-eserler-icin-yeni-egitim-merkezi/166679)
- ISAM Osmanlı Araştırmaları dergisinde "Osmanlıca Metinlerin Dijital/Otomatik Transkripsiyonu" başlıklı bir makale var; içeriği okunamadı. — [ISAM](https://osmanliarastirmalari.isam.org.tr/dergi/article/download/1195/1263)
- Dijital beşeri bilimler tarihçesini ve Osmanlıca uygulamalarını ele alan bir DergiPark makalesi daha mevcut (içerik doğrulanmadı). — [DergiPark](https://dergipark.org.tr/en/download/article-file/4957555)
- IRCICA'nın Osmanlıca matbu eserleri tarayıp aranabilir hâle getirdiği bildiriliyor (eski tarihli bir haber). — [haberler.com](https://www.haberler.com/osmanlica-arama-motoru-8427124-haberi/)

### Inferences
- TÜYEK'in OCR/HTR standartları ve korpus gündemi, kurum içinde yerel bir araç geliştirmekle uyumlu. Çalıştay raporundaki standart önerileri (metaveri, çıktı formatı) takip edilmeli.
- scriptott, kurumun kendi el yazısı verisini hem katkı olarak verebileceği hem de karşılığında açık model alabileceği en uygun yerli ortak görünüyor.

### Gaps
- YÖK Tez'de Osmanlıca OCR/HTR tezlerinin listesi çıkarılamadı.
- Milli Kütüphane ve BOA'nın (Cumhurbaşkanlığı Devlet Arşivleri) kendi OCR/HTR projesi hakkında kaynak bulunamadı.
- "Kalemiye" ve "Dijital Osmanlıca" adlı uygulamalar hakkında kaynak bulunamadı.

## 3. Mevcut araçlar ve servisler: bulut mu, yerel mi?

### Takeaway
Hazır servislerin çoğu bulut tabanlı (Osmanlica.com, Transkribus, osmanlicacevirmen.com, The Feather Pen). Yerel çalışan seçenekler şunlar: Kraken/eScriptorium ile OpenITI modelleri, Azra 1-Mini (0.8B VLM, GGUF dahil), CHURRO (3B) ve VLK (Windows, ticari).

### Cited Findings
- **Osmanlica.com (bulut):** OCR, alfabe çevirisi ve dil çevirisi web üzerinden. OCR yalnızca matbu nesih. — [osmanlica.com](https://osmanlica.com/); [DergiPark](https://dergipark.org.tr/en/download/article-file/4301287)
- **Transkribus (bulut, hesap gerekli):** OttomanTurkish_Print_1/v2, OttomanTurkish_generic, Ottoman Fatwa Manuscript gibi herkese açık modeller. Kendi sunucunuzda barındırılamıyor. — [Transkribus Print_1](https://www.transkribus.org/models/ottoman-turkish-print); [GitHub Kutlu24/ottoman-rag](https://github.com/Kutlu24/ottoman-rag)
- **VLK (yerel, Windows, ticari):** Tarama, OCR ve Osmanlıca okuma tek programda; Osmanlıca okuma modülü kurum bilgisayarında yerel çalışıyor (üretici beyanı). — [volkanyildiz.com.tr](https://www.volkanyildiz.com.tr/vlk-tarama-ocr-ve-osmanlica-okuma-tek-programda.html)
- **The Feather Pen (bulut):** Yapay zekâ taslak transkripsiyon çıkarıyor, uzman tarihçi onaylıyor, şüpheli kelimeler işaretleniyor. — [thefeatherpen.org](https://thefeatherpen.org/)
- **osmanlicacevirmen.com (bulut, ticari):** Fotoğraftan Osmanlıca okuma ve modern Türkçeye çeviri. — [osmanlicacevirmen.com](https://osmanlicacevirmen.com/osmanlica-belge-cevirme)
- **Kutlu24/ottoman-rag:** Kraken (OpenITI Ottoman print temel modeli) ile tam çevrimdışı HTR; CPU'da sayfa başına yaklaşık 1–2 dakika. Transkribus arka ucu ve Claude API ile soru-cevap ise internet gerektiriyor. Lisans henüz yok (tüm hakları saklı kabul edilmeli). — [GitHub Kutlu24/ottoman-rag](https://github.com/Kutlu24/ottoman-rag)
- **ortancasamuray/azra-osmanlica-ocr:** Kraken 7.3 satır algılama + Azra 1-Mini satır okuma + isteğe bağlı qwen3:14b (Ollama) ile yerel çeviri. Betikler `HF_HUB_OFFLINE=1` ile çevrimdışı çalışıyor; arayüz yalnızca localhost'ta. Yaklaşık 12 GB VRAM'li NVIDIA GPU ve ~15 GB disk ima ediliyor. Temiz matbu nesihte iyi; üstü çizili ve satır arası eklemeli el yazısı müsveddelerde zayıf; çok küçük parçalarda sayfada olmayan metin üretebiliyor (halüsinasyon). Kod GPL-3.0. — [GitHub](https://github.com/ortancasamuray/azra-osmanlica-ocr)

### Inferences
- Tamamen yerel, açık kaynak bir yazma eser okuma aracı için en gerçekçi temel iki yoldan biri: (a) Kraken/eScriptorium + OpenITI Osmanlıca temel modelinin kurum verisiyle ince ayarı; (b) Kraken segmentasyon + Azra/CHURRO tipi küçük VLM ile satır okuma.
- (b) seçeneğinde VLM'lerin halüsinasyon riski var. Kraken (CTC) modelleri sayfada olmayan metin üretmeye daha az eğilimli; bu, Waraqa tweet'inde de vurgulanan bir avantaj.
- M2 MacBook Air gibi bir donanımda Kraken ince ayarı fiilen yapılmış (YusufByn: 4 sa 38 dk, MPS). Bu, kurum içi eğitimin pahalı GPU olmadan da mümkün olduğunu gösteriyor.

### Gaps
- Azra 1-Mini'nin Apple Silicon/CPU üzerindeki hızı belgelenmemiş. GGUF sürümü var, ama satır başı süre bilinmiyor.
- VLK'nın doğruluk iddiaları bağımsız olarak doğrulanmamış.

## 4. GitHub ve Hugging Face'teki modeller, veri setleri ve kod

### Takeaway
2025–2026'da Osmanlıca için açık model sayısı belirgin biçimde arttı: Kraken ince ayarları (naskh, rika), Qwen-VL tabanlı LoRA/VLM'ler (Azra, kranidiotis) ve transliterasyon modelleri (enesyila, RikaOCR ByT5). Hepsi küçük veriyle eğitilmiş ve dağılım dışı belgelerde zayıf.

### Cited Findings
**Kraken (CTC, CPU dostu, eScriptorium uyumlu)**
- **YusufByn/htr-ottoman:** OpenITI Ottoman print temel modelinden (CC0), MAKHZAN 2026.1.2'nin 2.757 naskh satırıyla ince ayar. Önceden kaydedilmiş (pre-registered) protokolle 17 görülmemiş yazmada CER %37,03'ten %26,33'e indi; naskh alt kümesinde %35,16→%23,70, diğer yazılarda %38,41→%28,26. Eğitim MacBook Air (Apple Silicon, MPS) üzerinde 4 sa 38 dk sürdü. Model Zenodo'da (DOI 10.5281/zenodo.23502722); model lisansı CC BY-NC-SA 4.0, kod MIT. Test seti de MAKHZAN'dan, dolayısıyla farklı kaynağa genelleme test edilmemiş. — [GitHub](https://github.com/YusufByn/htr-ottoman)
- **umute642-boop/RikaOCR:** Kraken ile rika HTR (3.512 satırlık OpenITI/MAKHZAN alt kümesinden temel model, sonra 85 sayfa / 1.575 satır rika ile ince ayar) + ByT5-small ile Latin transliterasyon. Ayrı tutulmuş 9 belge / 132 satırda CER %22,77, WER %72,47. ByT5 transliterasyonu CER %17,05; transliterasyon verisi Ottoman Place Names Gazetteer'dan yaklaşık 14 bin çift. İki harici rika belgesinde genelleme zayıf; yazar bunu açıkça belirtiyor. Kod Apache-2.0; eScriptorium için GPU'lu Docker kurulumu var. — [GitHub](https://github.com/umute642-boop/RikaOCR)

**VLM tabanlı OCR (Hugging Face)**
- **OttomanNLP/Azra-1-Mini-0.8b:** 0.8B VLM, nesih (matbu/hat) ve rika (el yazısı) okuyor. Model kartına göre rika testinde %67,08 doğrulukla (100 − CER) Gemini 3.1 Pro ve Qwen 3.8 Max'in önünde birinci; nesihte %80,23 ile ikinci. Bunlar yayımlayanın kendi ölçümleri. Satır düzeyinde kırpılmış görüntülerle eğitilmiş, tam sayfa için uygun değil. Apache-2.0; topluluk GGUF sürümü mevcut (mradermacher). Atıf: Usta, Alpoğlu ve Günaydın, 2026 preprint. — [HF model](https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b); [README_TR](https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b/blob/main/README_TR.md); [GGUF](https://huggingface.co/mradermacher/Azra-1-Mini-0.8b-GGUF); [GitHub azra-osmanlica-ocr](https://github.com/ortancasamuray/azra-osmanlica-ocr)
- **OttomanNLP organizasyonu:** Osmanlıca NLP paketi; transliterasyon, OCR düzeltme ve yer adları gazetteer veri seti gibi odaklar. Akis-Ottoman-Dataset HF kopyası bildiriliyor. — [HF OttomanNLP](https://huggingface.co/OttomanNLP)
- **kranidiotis/ottoman-ocr-qwen2.5-vl-7b:** Qwen2.5-VL-7B üzerine LoRA; Arap harfli Osmanlıcayı doğrudan Latin harfli modern Türkçeye aktarıyor. Bilimsel transkripsiyon değil. — [HF](https://huggingface.co/kranidiotis/ottoman-ocr-qwen2.5-vl-7b)
- **CHURRO (3B, açık ağırlık):** Osmanlıca dahil 46 dil kümesi. — [GitHub stanford-oval/Churro](https://github.com/stanford-oval/Churro)
- **hkucuktas/Ottoman (HF Space):** Osmanlıca demo alanı; içeriği doğrulanmadı. — [HF Space](https://huggingface.co/spaces/hkucuktas/Ottoman)

**Transliterasyon / transkripsiyon (metin→metin)**
- **enesyila/Ota-Translit-Qwen3.5-4B:** Qwen3.5-4B LoRA; Arap harfli Osmanlıcayı İslâm Ansiklopedisi (İA) akademik transkripsiyon standardına çeviriyor. Yazar, modelin metnin dönemini tespit etmediğini, oysa imla kurallarının yüzyıla göre değiştiğini not ediyor. Eşlik eden Ota-Translate modeli sadeleştirilmiş Latin metni modern Türkçe ve İngilizceye çeviriyor. — [HF Ota-Translit](https://huggingface.co/enesyila/Ota-Translit-Qwen3.5-4B); [HF Ota-Translate](https://huggingface.co/enesyila/Ota-Translate-Qwen3.5-4B)
- Osmanlica.com alfabe çevirisi: 7.500 kelimelik testte %98 kelime doğruluğu (bulut, kapalı). — [DergiPark](https://dergipark.org.tr/en/download/article-file/4301287)

**Veri setleri**
- OpenITI MAKHZAN (CC BY-NC-SA 4.0; Osmanlıca satırlar dahil). — [Zenodo](https://zenodo.org/records/19861912)
- Akis-Ottoman-Dataset (matbu; GitHub verimsu). — [GitHub](https://github.com/verimsu/Akis-Ottoman-Dataset)
- Osmanlica-com/OttomanPages: düzen (layout) segmentasyonu benchmark'ı (gazete, kadı sicili, nüfus defteri, yazma); metin bölgeleri işaretli, transkripsiyon yok. Zenodo'da. — [GitHub](https://github.com/Osmanlica-com/OttomanPages)
- CHURRO-DS'nin Osmanlıca kısmı (Osman Ağa el yazması). — [arXiv 2509.19768](https://arxiv.org/pdf/2509.19768)
- Uyarı: HF'deki "turkish-ocr" sentetik veri setleri modern Türkçe içindir, Osmanlıca değil. — [HF emredeveloper/turkish-ocr](https://huggingface.co/datasets/emredeveloper/turkish-ocr)

### Inferences
- Yerel ve offline bir araç için en sağlam başlangıç noktası: Kraken + OpenITI Osmanlıca temel modeli (CC0) + MAKHZAN ve kurum verisiyle ince ayar. Böylece hem lisans hem donanım (CPU/Apple Silicon) kontrol altında kalır.
- Azra 1-Mini, Apache-2.0 lisansı ve 0.8B boyutuyla yerel bir "ikinci okuyucu" ya da karşılaştırma modeli olarak denenebilir. Bağımsız doğrulama yok, ve VLM halüsinasyonu riskine karşı çıktıları Kraken ile çapraz kontrol edilmeli.
- OCR (Arap harfli metin) ile transkripsiyon (Latin harfli İA/IJMES) ayrı aşamalar olarak tasarlanmalı. RikaOCR ve enesyila bu ayrımı açıkça yapıyor; kranidiotis gibi uçtan uca "modern Türkçe" modeller akademik kullanım için uygun değil.

### Gaps
- Azra 1-Mini ve kranidiotis modellerinin eğitim verisi büyüklüğü ve lisans ayrıntıları HF sayfaları açılamadığı için doğrulanamadı.
- gusta-bib/ottoman-htr'deki Azra 1/2 sonuçlarının tam tablosu alınamadı.

## 5. Bildirilen özgül zorluklar

### Takeaway
Raporlanan başlıca sorunlar şunlar: el yazısı türlerinde (rika, talik, divani) az ve dağınık eğitim verisi; belge ve kaynak dışına genelleyememe; ya/kef gibi harf karışmaları; müsveddelerdeki çizik ve satır arası eklemeler; OCR hatalarının transkripsiyona taşınması; dönemlere göre değişen imla ve transkripsiyon standartları; kurumlar arası telif ve yeniden dağıtım kısıtları.

### Cited Findings
- Ya/kef karışmaları, Osmanlıca satır HTR hata analizinde ayrı başlık olarak inceleniyor. — [GitHub gusta-bib/ottoman-htr](https://github.com/gusta-bib/ottoman-htr)
- Model, rastgele bölmede iyi görünse de görülmemiş kitap/belgede belirgin şekilde kötüleşiyor (AKİS rastgele bölme ile kitap-ayrık bölme farkı; RikaOCR'ın iki harici belgedeki başarısızlığı; YusufByn'in harici test seti bulamaması). — [ertugd/akis-code-v1](https://github.com/ertugd/akis-code-v1); [RikaOCR](https://github.com/umute642-boop/RikaOCR); [htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- Müsvedde el yazısında üstü çizili metin ve satır arası eklemeler başarımı düşürüyor; küçük parçalarda VLM sayfada olmayan metin üretebiliyor. — [azra-osmanlica-ocr](https://github.com/ortancasamuray/azra-osmanlica-ocr)
- Transliterasyon, OCR hatasını düzeltemez; iki aşama ayrı değerlendirilmeli. CER'in "doğruluk yüzdesi" olarak sunulması yanıltıcı olabilir. — [RikaOCR](https://github.com/umute642-boop/RikaOCR)
- İA transkripsiyon modeli dönem tespiti yapmıyor; imla kuralları yüzyıla göre değişiyor. — [HF enesyila/Ota-Translit](https://huggingface.co/enesyila/Ota-Translit-Qwen3.5-4B)
- CER değerleri aynı normalizasyon fonksiyonu kullanılmadan karşılaştırılamaz. — [htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- Görüntülerin yeniden dağıtım hakları belirsiz olduğu için bazı test setlerinin (Osmanlica.com rika, YÖK tez faksimileleri, CHURRO kaynaklı Osman Ağa) görüntüleri paylaşılmıyor. — [gusta-bib/ottoman-htr](https://github.com/gusta-bib/ottoman-htr)
- AKİS'te sözlük kullanımı sonucu ciddi etkiliyor: test sözlüğüyle CER %2,25, genel dönem sözlüğüyle %3,68; WER %6,42'den %16,61'e çıkıyor. Bu, Türkçe, Arapça ve Farsça karışık kelime hazinesi için büyük bir dönem sözlüğünün değerini gösteriyor. — [ResearchGate](https://www.researchgate.net/publication/366312935_Transcription_of_Ottoman_Machine-Print_Documents)
- Rika'da noktaların birleşmesi ve çengellerin yassılaşması, onu nesihten ayıran özellikler olarak tanımlanıyor; bu da tanımayı zorlaştırıyor. — [Vikipedi: Rika](https://tr.wikipedia.org/wiki/Rika)

### Inferences
- Kurum, kendi koleksiyonundaki yazı türleri ve dönemleri için yazı türü başına birkaç yüz ile birkaç bin satırlık ground truth üretmeden güvenilir sonuç alamayacak. Bunun için eScriptorium'da "model önersin, uzman düzeltsin, model yeniden eğitilsin" döngüsü en uygun iş akışı görünüyor. Bu bir çıkarımdır; RikaOCR ve YusufByn çalışmalarındaki küçük veriyle elde edilen iyileşmeler buna işaret ediyor.
- Osmanlıcaya özgü ek harfler (پ چ ژ گ ڭ) ile Arapça ve Farsça kelime hazinesinin, model karakter seti ve sözlük/dil modeli düzeyinde açıkça ele alınması gerekir.

### Gaps
- Osmanlıcaya özgü ek harflerin (پ چ ژ گ ڭ) tanıma hatalarına katkısını ölçen özel bir çalışma bulunamadı.
- Talik ve divani için ayrı raporlanmış CER değeri bulunamadı. Siyakat için hiç çalışma bulunamadı.
