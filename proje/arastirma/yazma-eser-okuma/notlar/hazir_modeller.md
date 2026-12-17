# Arap harfli el yazması (Arapça / Farsça / Osmanlıca) için hazır, indirilebilir HTR ve VLM modelleri (Aralık 2026 itibarıyla)

> Yöntem notu: Bu oturumda huggingface.co, arxiv.org ve acrps.ai sayfalarına doğrudan erişim (WebFetch) ağ kısıtı nedeniyle başarısız oldu. Tüm bulgular WebSearch (extended) özetlerinden geliyor. Sayıları birincil PDF'lerden ya da model kartlarından doğrulamadım. Kesin olmayan yerler işaretlendi. Hiçbir rakam uydurulmadı. Kaynaklar arasında çelişki varsa açıkça belirtildi.

## 1. El yazmalarına özel tarihî Arapça modeller (klasik HTR + küçük transformer)

### Takeaway
Yerelde çalıştırılabilecek, el yazmasına özel ve hazır indirilebilen gerçek modeller var. En somut olanlar: Zenodo'daki Muharaf Kraken modelleri (~20 MB, CPU'da çalışır), HAFITH (Apache-2.0, satır tanıyıcı), HATFormer ve "Phoenix/Athar" kompakt çok alanlı HTR. Ancak bunların hepsi **satır** düzeyinde çalışıyor ve ayrı bir sayfa/satır bölütleyici gerektiriyor. Raporlanan CER değerleri test setine göre aşağı yukarı %5 ile %33 arasında; Mağribî hat en zorlu hat.

### Cited Findings
**Kraken / Zenodo**
- Muharaf üzerinde eğitilmiş Kraken tanıma modeli Zenodo kaydı 14295489'da (dosya `muharaf_rec_best.mlmodel`, ~20.1 MB). Eşleşen Kraken satır/sayfa **bölütleme** modeli kayıt 14295555'te. — [Zenodo 14295489](https://zenodo.org/records/14295489); [Zenodo 14295555](https://zenodo.org/records/14295555)
- Muharaf veri seti (Saeed vd., NeurIPS 2024 Datasets & Benchmarks): 19. yüzyıl başından 21. yüzyıl başına kadar 1.600'den fazla tarihî el yazması Arapça sayfa, poligon satır koordinatlarıyla birlikte. Kod ve veri GitHub'da. — [GitHub MehreenMehreen/muharaf](https://github.com/MehreenMehreen/muharaf)
- Orijinal Muharaf baz çizgisi tüm veri setinde CRNN ile %14.9 CER olarak aktarılıyor. HATFormer, Muharaf'ta en iyi %8.6 CER bildiriyor (aynı özetteki bir tabloda %11.7 de geçiyor, yani kaynaklar arasında tutarsızlık var). — [HATFormer (HF paper page)](https://huggingface.co/papers/2410.02179); [ResearchGate HATFormer](https://www.researchgate.net/publication/384630312_HATFormer_Historic_Handwritten_Arabic_Text_Recognition_with_Transformers)
- AraMS-28k (arXiv 2608.26921), Muharaf Kraken modelini kendi verisiyle ince ayarlıyor. Kitap bazında CER: Rık'a test kitabında %11.65, Nesih test kitabında %22.62, Mağribî test kitabında %32.71. İnce ayarlı model HF'de `Archatext/HTR_model_Finetued_Arams-28k` adıyla duruyor. AraMS-28k, kendisini "kamuya açık en büyük satır düzeyli tarihî Arapça el yazması veri seti" olarak tanımlıyor ve kenar notu (hamiş) ile ekleme işareti etiketleri de içeriyor. — [AraMS-28k arXiv](https://arxiv.org/html/2608.26921v1); [HF Archatext](https://huggingface.co/Archatext/HTR_model_Finetued_Arams-28k)
- OpenITI basılı Arap harfli Kraken baz modeli (Kiessling, 2022, CC0). Gerçek basılı veriyle eğitilmiş: Arapça ~23 bin, Farsça ~17 bin, Urduca ~11 bin, Osmanlıca ~7.100 satır. Asıl amacı özel modellere ince ayar için temel olmak. **Basılı metin içindir, el yazması için değil.** — [Zenodo 7050270](https://zenodo.org/record/7050270/export/xd)
- OpenITI MAKHZAN: Arapça, Farsça, Osmanlıca ve Urduca basma ve **yazma** verisi içeren açık, etiketli bir veri seti. Farsça kısmı Hâfız ve Sa'dî yazmalarından derlenmiş. Kendi modelini eğitmek için kullanılabilir. — [JOHD MAKHZAN](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.465)
- 2026 tarihli bir çalışmaya göre Kraken'in varsayılan kurulumu Arapça destekli bir modelle gelmiyor; modeli ayrıca indirmek gerekiyor. — [arXiv 2608.22366](https://arxiv.org/pdf/2608.22366)
- Kraken model deposu belgeleri (modeller `kraken get` ile Zenodo/HTRMoPo deposundan çekilebiliyor). — [kraken.re repo docs](https://kraken.re/6.0.0/advanced/repo.html)

**HAFITH (mdnaseif/hafith)**
- Model kartı: tarihî Arapça yazmalar için OCR modeli, **%5.10 CER** iddiası (yazarların kendi kombine benchmark'ında, bağımsız doğrulama yok). Kartta belirtilen bileşenler: native-resolution görüntü kodlayıcı, sıfırdan eğitilmiş RoBERTa-Large metin çözücü, 64K Arapça kelime dağarcıklı Aranizer tokenizer, 350 Arapça font ile üretilmiş 1M sentetik yazma-benzeri örnekle ön eğitim. Lisans Apache-2.0. İlgili veri setleri: `mdnaseif/hafith-combined-benchmark`, `mdnaseif/hafith-synthetic-1m`. Sınırlamalar: önceden bölütlenmiş **satır** görüntüsü istiyor, tam sayfa için ayrı bölütleyici lazım; modern kelime dağarcığıyla eğitildiği için arkaik terimleri kaçırabiliyor. — [HF hafith README](https://huggingface.co/mdnaseif/hafith/blob/main/README.md); [config](https://huggingface.co/mdnaseif/hafith/blob/main/config.json)
- `rakansuliman/arabic-htr-small`: CNN–Transformer–CTC satır tanıyıcı. Kartında "daha önceki küçük model" olarak geçiyor. — [HF rakansuliman/arabic-htr-small](https://huggingface.co/rakansuliman/arabic-htr-small)

**Phoenix / Athar (arXiv 2608.19385, "Beyond Recognition: Compact Multi-Domain Arabic Manuscript HTR…")**
- İki büyük held-out sette karakter ağırlıklı CER %19.98'den %14.93'e düşmüş (göreli %25.3 iyileşme). TariMa setinde hafif gerileme var (%10.39 → %10.72). Top-25 beam içinden en iyi aday seçilse (Oracle@25) CER %5.82'ye iniyor, ancak otomatik seçim yöntemleri (reranking, MBR, CTC-posterior QE vb.) bu boşluğun %4'ünden azını geri kazanabiliyor. HTML başlığı "Phoenix and Athar: Compact Multi-Domain HTR with Evidence-Aware Review". — [arXiv abs](https://arxiv.org/abs/2608.19385); [HTML](https://arxiv.org/html/2608.19385); [Pith özeti](https://pith.science/paper/2608.19385)

**Diğer**
- `Youssefx64/Raqim_OCR_Arabic`: Qwen3-VL-2B-Instruct, tarihî el yazması Arapça satırları üzerinde LoRA ile ince ayarlanmış. Muharaf (CC BY-NC-SA 4.0) ile eğitildiği için **ticari olmayan** lisansta. — [HF Raqim](https://huggingface.co/Youssefx64/Raqim_OCR_Arabic)
- `saai-sa/ATHR-OCR-v1` adlı bir HF modeli arama sonuçlarında ATHAAR bağlamında çıktı, ancak detaylarını doğrulayamadım. — [HF saai-sa/ATHR-OCR-v1](https://huggingface.co/saai-sa/ATHR-OCR-v1)
- "Historic-Arabic-OCR (Shaza2004)" için hiçbir sonuç bulunamadı.

### Inferences
- Yerelde ve küçük donanımda çalışacak en gerçekçi "hazır" yol Kraken + Muharaf bölütleme ve tanıma modelleri (~20 MB, CPU). Ancak Muharaf ağırlıklı olarak 19.–21. yüzyıl Levant arşiv belgelerinden oluştuğu için, Osmanlı ve klasik dönem nesih/talik yazmalarında doğrudan kullanıldığında yüksek hata beklenmeli. AraMS-28k'de Nesih için %22.6 CER bu beklentiyi destekliyor. Kendi yazmalarımızdan birkaç yüz satırla ince ayar neredeyse zorunlu görünüyor.
- HAFITH ve HATFormer transformer tabanlı satır modelleri. Parametre sayılarını doğrulayamadım, ama RoBERTa-Large çözücü (~yüzlerce milyon parametre düzeyi) M2 MacBook Air'de PyTorch CPU ya da MPS ile satır başına çalıştırılabilir boyutta olmalı. Bu bir çıkarım, test edilmedi.

### Gaps
- HAFITH'in parametre sayısı ve veri seti bazında (Muharaf, KHATT vb.) CER dökümü: HF sayfası açılamadı.
- Muharaf Kraken modelinin resmî test CER değeri bulunamadı.
- Phoenix/Athar'ın parametre sayısı, ağırlıklarının yayımlanıp yayımlanmadığı ve lisansı doğrulanamadı.
- KITAB/OpenITI'nin el yazması Farsça/Osmanlıca Kraken modeli: resmî bir kaynakta bulunamadı.

## 2. NakbaNLP 2026 paylaşımlı görevi (AR-MS): el yazması Arapça HTR liderlik tablosu ve yayımlanan modeller

### Takeaway
LREC 2026'daki NakbaNLP 2026 görevi (Ömer es-Salih hatıratı; Rık'a ve Nesih el yazısı satırları), 2026'da el yazması Arapça HTR için en somut kamuya açık karşılaştırma. Kazananlar 3B boyutunda Qwen2.5-VL tabanlı VLM ince ayarları; satır başına CER yaklaşık %8. Birinciliği iki ekip de sahipleniyor: Ketaba-OCR (satır başına CER) ve Misraj Baseer-Nakba (WER / korpus CER).

### Cited Findings
- Görev tanımı: el ile transkripsiyon alt görevi (Subtask 1) ve otomatik HTR alt görevi (Subtask 2). Veri Filistin Hafızası / Ömer es-Salih hatıratından. — [ACL overview 2026.nakbanlp-1.7](https://aclanthology.org/2026.nakbanlp-1.7/); [Proceedings volume](https://aclanthology.org/volumes/2026.nakbanlp-1/)
- Organizatör sayfası, Subtask 2'de Ketaba OCR'ı satır başına CER 0.082 ve WER 0.259 ile birinci gösteriyor. Organizatör baz çizgisi, gizli test setinde korpus düzeyinde CER 0.368 ve WER 0.691. — [ACRPS görev sayfası](https://acrps.ai/nakba-nlp-manu-understanding-2026) (arama özetinden)
- **Ketaba-OCR**: Qwen2.5-VL-3B tabanlı. Temel model sherif1313'ün Arapça-İngilizce el yazısı OCR v3 modeli; üzerine QLoRA (4-bit) uygulanmış. Bellek ihtiyacının ~40 GB'tan ~8 GB'a indiği belirtiliyor. Görev Rık'a ve Nesih satırlarını kapsıyor. Satır başına CER 0.0819 / WER 0.2588; karşılaştırmada ince ayarlı QARI-3 CER 0.2635'te kalıyor. HF: `HassanB4/Ketaba-OCR-LoRA` (kartta repo adı yer yer "Ketab-OCR-LoRA" diye geçiyor, ID'leri kontrol etmek gerekiyor). — [HF Ketaba-OCR-LoRA](https://huggingface.co/HassanB4/Ketaba-OCR-LoRA); [ACL 2026.nakbanlp-1.21](https://aclanthology.org/2026.nakbanlp-1.21/); [LREC özet](https://lrec.elra.info/lrec2026-ws-nakbanlp-21)
- **Misraj AI / Baseer-Nakba**: Nakba verisinde WER 0.24 ve CER 0.08 ile SOTA ve "liderlik tablosunda birincilik" iddia ediyor. WER bazında birinci (0.2440); genel bakış makalesine göre korpus CER'de de önde. — [ACL 2026.nakbanlp-1.27 PDF](https://aclanthology.org/2026.nakbanlp-1.27.pdf); [ACL overview PDF](https://aclanthology.org/2026.nakbanlp-1.7.pdf)
- **Al-Warraq** (Arap Açık Üniversitesi): birkaç OCR/HTR modelini karşılaştırıp en uygununu eğitmiş. CER 0.1142 / WER 0.378 ile 5. sırada. Temel model doğrulanamadı. Aynı adlı başka bir GitHub "Warraq" yerel OCR uygulaması (Arabic-GLM-OCR-v2 + PP-DocLayoutV3) ile karıştırılmamalı. — [ACL 2026.nakbanlp-1.26](https://aclanthology.org/2026.nakbanlp-1.26/)
- **Mubsir OCR** (takım adı "Not Gemma", Helwan Üniversitesi): uçtan uca VLM tabanlı. 15.962 eğitim ve 2.095 doğrulama satırıyla eğitilmiş. Temel model doğrulanamadı. — [ACL 2026.nakbanlp-1.42](https://aclanthology.org/2026.nakbanlp-1.42/)
- `rakansuliman/qwen35-9b-arabic-manuscript-htr`: Qwen3.5-9B VLM, kırpılmış el yazması satır görüntüsünden Arapça transkripsiyon üretiyor. Seçilen Stage-2 modelinde korpus CER 0.1252 / WER 0.3391; "Omar" doğrulama setinde CER 0.1395 / WER 0.3625. Bu modelin GGUF sürümü bulunamadı. — [HF model kartı](https://huggingface.co/rakansuliman/qwen35-9b-arabic-manuscript-htr)
- ArEssays (arXiv 2611.32211), Ketaba-OCR-LoRA'yı öğrenci el yazısı üzerinde baz çizgisi olarak kullanmış ve %88.1 exact WER raporluyor. Yani alan dışına çıkınca model çöküyor. — [ArEssays](https://arxiv.org/pdf/2611.32211)

### Inferences
- NakbaNLP verisi 20. yüzyıl Filistin hatıratı (Rık'a/Nesih); klasik dönem yazmalarını temsil etmiyor. Kazanan modellerin %8 CER'i bu tek el ve tek alan için geçerli. ArEssays'teki %88 WER, alan dışı genellemenin zayıf olduğunu gösteriyor.
- 3B Qwen2.5-VL tabanlı LoRA modelleri, 4-bit nicemlemeyle teorik olarak 16 GB M2'de MLX (mlx-vlm) ya da llama.cpp ile çalıştırılabilir. Ancak LoRA'nın birleştirilip (merge) dönüştürülmesi gerekiyor; hazır MLX/GGUF sürümü bulunamadı. Bu bir çıkarım, test edilmedi.

### Gaps
- Organizatörün tam liderlik tablosu (tüm takımlar): acrps.ai açılamadı.
- Ketaba-OCR'ın LoRA rank'i ve adapter boyutu (genel bakışta "to be confirmed").
- Baseer-Nakba ağırlıklarının açık olup olmadığı ve lisansı doğrulanamadı.

## 3. Arapça OCR VLM'leri (Qari, Baseer, Nuqta, CHURRO, Qwen-VL vb.): el yazması performansı, halüsinasyon, Mac'te yerel çalıştırma

### Takeaway
Basılı Arapça için güçlü olan VLM'ler (Qari-OCR, Baseer, Nuqta, Waraqa vb.) tarihî el yazmalarında **çöküyor**: CER değerleri %60 ile %250 arasında, ciddi halüsinasyon var. Bağımsız 2026 çalışmaları açıkça "Arapçaya özel OCR ayarı, tarihî yazma görüntülerinde sağlamlık garanti etmez" sonucuna varıyor. En iyi zero-shot sonuç kapalı ve bulut tabanlı Gemini 3 Flash'ta (orta çağ bilimsel yazmalarında ~%16–22 CER); bu da yerel değil.

### Cited Findings
- **Qari-OCR** (NAMAA-Space, Qwen2-VL-2B tabanlı). v0.2'de basılı veride CER 0.061 / WER 0.160. v0.3 kartında CER 0.300; el yazısı yeteneği "başlangıç düzeyinde" olarak tanımlanıyor. — [arXiv 2506.02295](https://arxiv.org/pdf/2506.02295); [HF Qari v0.3](https://huggingface.co/NAMAA-Space/Qari-OCR-v0.3-VL-2B-Instruct)
- "When Do VLMs Help Arabic Manuscript OCR?" (arXiv 2608.22366) bulguları:
  - Qari-OCR Muharaf'ta %167.2 normalize CER ile en güçlü halüsinasyon örüntüsünü gösteriyor.
  - Qwen tek başına Muharaf satır CER %70.4 (keskinleştirme ile %67.2); medyan CER %55.8, Tesseract'ta %77.4.
  - Tesseract çıktısını Qwen'e koşullandırınca CER %69.2'den %60.6'ya iniyor.
  - Bu yaklaşım Mağribî yazmalarda ve gerçekçi öğrenci el yazısında performansı kötüleştiriyor.
  - (Rakamlar arama özetlerinden; PDF'ten doğrulanmadı.)
  - — [arXiv abs 2608.22366](https://arxiv.org/abs/2608.22366); [HTML](https://arxiv.org/html/2608.22366v1); [Pith](https://pith.science/paper/2608.22366)
- **ATHAAR** (arXiv 2611.08091, orta çağ bilimsel Arapça yazmaları):
  - Gemini 3 Flash tüm ayarlarda en iyi, CER %16.3–21.7. Alphaxiv özeti 3-shot için %18.9 veriyor; küçük bir tutarsızlık var.
  - CHURRO (3B, tarihî belgeye özel VLM): zero-shot CER %75.3–120.3, 3-shot %59.3–87.3; WER her ayarda %100'ün üstünde.
  - Qari-OCR: zero-shot CER %78.7–100.7, 3-shot'ta %154.5–252.9'a fırlıyor.
  - Yazarların sonucu: ne tarihî belgeye ne de Arap yazısına özelleşmek, bu yazmalarda kullanılabilir performans sağlıyor.
  - Anotatörler arası uyum: %2.6 CER.
  - — [ATHAAR arXiv](https://arxiv.org/pdf/2611.08091); [HTML](https://arxiv.org/html/2611.08091); [alphaxiv DE](https://www.alphaxiv.org/de/abs/2611.08091)
- **Baseer** (Misraj): Qwen2.5-VL-3B-Instruct tabanlı, belgeden Markdown'a OCR. 500 bin görüntü-metin çifti (300 bin sentetik, 200 bin gerçek) ile eğitilmiş; görüntü kodlayıcı dondurulmuş. Kendi Misraj-DocOCR setinde WER 0.25. Düzeltilmiş KITAB-Bench'te bir analize göre WER 0.65 / CER 0.48. Basılı ve belge odaklı. — [Baseer arXiv](https://arxiv.org/html/2509.18174v1); [Misraj blog](https://misraj.ai/en/blogs/baseer-arabic-document-ocr-vlm-misraj); [Misraj model sayfası](https://misraj.ai/en/models/baseer)
- **Nuqta OCR** (arXiv 2612.03484): basılı Arapça belgede harekeyi sadık koruma odaklı açık VLM'ler. El yazması sonucu bulunamadı. — [Nuqta arXiv](https://arxiv.org/pdf/2612.03484)
- **Mac'te yerel VLM**: Bir GitHub mini-benchmark, Qwen2.5-VL-3B'yi Apple M4'te MLX ile 300 KITAB-Bench satırında çalıştırmış. Basılı Arapçada Tesseract ile eşit (%2.3 medyan CER). Tarihî yazma alt kümesi en zayıf alan; yazar mlx-vlm ile cihaz üzerinde LoRA ince ayarı planlıyor. — [GitHub Arabic-OCR-Mini-Benchmark](https://github.com/maixuanbach174/Arabic-OCR-Mini-Benchmark)
- Qwen3.5-9B'nin genel GGUF sürümleri mevcut (ör. unsloth), ve aynı tabanın Vietnamca HTR ince ayarı GGUF + mmproj olarak yayımlanmış. Bu, el yazması ince ayarlarının da GGUF'a dönüştürülebileceğini gösteriyor; ancak Arapça yazma ince ayarının GGUF'u bulunamadı. — [unsloth Qwen3.5-9B-GGUF](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF); [visssoftjsc VN-HTR-GGUF](https://huggingface.co/visssoftjsc/Qwen3.5-9B-VN-HTR-GGUF)
- **Sadece basılı metin için olanlar (el yazmasında kapsam dışı)**: Waraqa, Ketab OCR, Tahweel, Baseer, Nuqta, Qari v0.2 basılı kitap ve belge için tasarlanmış. Bunların el yazmasında işe yaramadığı Qari için yukarıdaki %167 ve %250 CER sonuçlarıyla ölçülmüş durumda. Waraqa kullanıcının ilettiği tweet'te zaten el yazısı ve yazmaları "known limitation" olarak listeliyor (kaynak: kullanıcının yapıştırdığı tweet metni, URL x.com/alihfadel/status/2132868295531589927).

### Inferences
- Genel amaçlı ya da Arapça-basılı VLM'leri zero-shot kullanmak, yazma eserlerde halüsinasyon riski nedeniyle (özellikle few-shot verildiğinde) güvenilir değil. VLM kullanılacaksa mutlaka hedef koleksiyonun kendi satırlarıyla LoRA ince ayarı gerekiyor; NakbaNLP kazananlarının hepsi bunu yaptı.
- M2 MacBook Air'de pratik sınırlar (çıkarım, test edilmedi): 2–3B VLM'ler 4-bit MLX'te birkaç GB RAM ile rahat çalışır; 8–9B (Qwen3.5-9B) 4-bit'te ~5–6 GB gerektirir ve 16 GB RAM'de çalışabilir, ancak satır başına saniyeler mertebesinde yavaş olur; 8 GB RAM'li M2'de sınırda kalır. Kraken (~20 MB) ve CTC tabanlı küçük modeller CPU'da hızlıdır.

### Gaps
- AIN (Arapça VLM) ve Arabic-Nougat için el yazması sonucu bulunamadı. Bunlar basılı ve belge odaklı.
- dots.ocr, olmOCR ve Mistral-OCR'ın tarihî Arapça yazma sonuçları bulunamadı.
- CHURRO-3B'nin HF/MLX dağıtımı ve lisansı doğrulanmadı.

## 4. Farsça nesta'lik / Osmanlıca talik-rık'a modelleri

### Takeaway
Osmanlıca ve Farsça el yazmaları için açık, indirilebilir ve iyi bir model **neredeyse yok**. En olgun seçenekler Transkribus'un (bulut tabanlı ve kapalı, yerel değil) Osmanlıca modelleri. Açık tarafta yalnızca OpenITI veri ve baz modelleri ile birkaç deneysel HF modeli var. Farsça Bina-0.4 modelinin yazarı, modelin yazmalarda çalışmadığını açıkça söylüyor.

### Cited Findings
- Transkribus "OttomanTurkish_generic" modeli: el yazısı ve basılı Osmanlıca (MultiHTR projesi, Milanka Matić-Chalkitis). El yazısı eğitim verisinde "Mecmua" şiir mecmuası ve Keşfî'nin şiirleri var; doğrulama CER'i %11.6. — [Transkribus model](https://www.transkribus.org/models/ottoman-turkish-generic); [Transkribus blog](https://www.transkribus.org/blog/can-ai-read-arabic-script-transkribus)
- Transkribus "Ottoman Fatwa Manuscript" modeli: doğrulama CER'i %5.94, tarih aralığı 14.–19. yüzyıl. — [Transkribus fatwa model](https://www.transkribus.org/models/ottoman-fatwa-manuscripts)
- Digital Ottoman Corpora: 19. yüzyıl basılı süreli yayınlar için model (%7.21 CER). El yazısı rık'anın çok daha zor olduğunu ve bunun için yapay zekâ araçlarının henüz gelişmediğini belirtiyor. — [Transkribus blog Kırmızıaltın](https://blog.transkribus.org/en/transforming-ottoman-turkish-texts-with-suphan-kirmizialtin); [Digital Ottoman Corpora HTR](https://www.digitalottomancorpora.org/copy-of-htr-1)
- Ottoman Text Recognition Network (Viyana Üniversitesi). — [OTRN](https://otrn.univie.ac.at/)
- Bir kişisel GitHub projesi, Zenodo'da OpenITI Osmanlıca Kraken baz modeli (kayıt 7050342) ve bir "Fatwa" modelini varsayılan olarak kullandığını yazıyor. Resmî kaynaktan doğrulanamadı. — [GitHub Kutlu24/ottoman-rag](https://github.com/Kutlu24/ottoman-rag)
- Farsça Bina-0.4-Rizeh: genel Farsça OCR. Kartında tarihî nesta'lik ve şikeste yazmalarında, satırlar doğru kırpılmış olsa bile **%67 CER** veriyor ve yazmalarda kullanılmamasını öneriyor. — [HF Bina-0.4-Rizeh README](https://huggingface.co/Reza2kn/Bina-0.4-Rizeh/blob/main/README.md)
- `saeidseyfi/khattat-parseq`: Farsça, Arapça ve İngilizce el yazısı satır tanıyıcı (PARSeq). Modern el yazısı; tarihî performansı belirtilmemiş. — [HF khattat-parseq](https://huggingface.co/saeidseyfi/khattat-parseq)
- PHCR-DB25: 5 tarihî Farsça nesta'lik kitaptan karakter görüntüleri. Model değil, veri seti. — [HF PHCR-DB25](https://huggingface.co/datasets/iarata/PHCR-DB25)
- "Cross-Lingual Learning within Arabic Script for Low-Resource HTR" (arXiv 2605.02089) arama sonuçlarında çıktı; içeriği doğrulanmadı. — [arXiv 2605.02089](https://arxiv.org/pdf/2605.02089)

### Inferences
- Osmanlıca yazma eserler (talik, rık'a, divani, nesih) için hazır ve açık bir yerel model yok. Gerçekçi yol şu: Kraken (OpenITI baz modeli ya da Muharaf modeli) veya bir 2–3B VLM, kendi arşivimizden etiketlenmiş birkaç yüz ile birkaç bin satırla ince ayarlanır. Transkribus modelleri iyi bir referans noktası (CER %6–12), ancak bulut tabanlı ve kapalı.

### Gaps
- Divani ve talik hatlarına özel herhangi bir model ya da benchmark bulunamadı.
- OpenITI Osmanlıca Kraken modelinin (Zenodo 7050342) içeriği doğrulanamadı.

## 5. Yazmalar üzerinde modelleri karşılaştıran benchmark ve leaderboard'lar

### Takeaway
Tek ve birleşik bir leaderboard yok. Karşılaştırmalar dağınık: Muharaf (CRNN %14.9 → HATFormer %8.6), NakbaNLP 2026 (VLM-LoRA ~%8 satır CER), ATHAAR (Gemini %16–22, açık VLM'ler %59+), AraMS-28k (Kraken ince ayarı, Rık'a %11.7, Nesih %22.6, Mağribî %32.7), HAFITH kombine benchmark (%5.1, yazarların kendi ölçümü). Test setleri farklı olduğu için sayılar doğrudan karşılaştırılamaz.

### Cited Findings
- KITAB-Bench'in tarihî yazma alt kümesi, küçük VLM'lerin en zayıf olduğu alan. — [GitHub Arabic-OCR-Mini-Benchmark](https://github.com/maixuanbach174/Arabic-OCR-Mini-Benchmark)
- "Does a Modern-Handwriting Warm-Up Help Historical Arabic OCR?" (arXiv 2608.22316): Muharaf ve KHATT üzerinde Qwen2.5-VL-7B ve TrOCR varyantlarını değerlendiriyor (sayılar alınamadı). — [arXiv 2608.22316](https://arxiv.org/html/2608.22316)
- InkSight (EACL 2026 demo): yapay zekâ destekli tarihî el yazması analizi. — [ACL 2026.eacl-demo.20](https://aclanthology.org/2026.eacl-demo.20.pdf)
- Diğer sayılar için yukarıdaki bölüm 1–3'teki kaynaklara bakılabilir.

### Inferences
- Hangi modelin bizim arşive uyduğunu ancak kendi yazmalarımızdan 100–300 satırlık küçük bir test seti hazırlayıp Kraken-Muharaf, HAFITH, bir Qwen-VL LoRA ve Transkribus Osmanlıca modelini karşılaştırarak anlayabiliriz.

### Gaps
- KITAB-Bench el yazması alt kümesinde model bazlı tam tablo alınamadı.
- 2026 sonu itibarıyla tüm bu modelleri tek bir test setinde kıyaslayan bağımsız bir leaderboard bulunamadı.
