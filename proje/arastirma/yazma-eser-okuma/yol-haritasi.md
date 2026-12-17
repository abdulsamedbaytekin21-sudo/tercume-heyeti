# Yazma eser okuma aracı: yol haritası

Hedef: Osmanlıca, Arapça ve Farsça yazmaları (nesih, talik, rik'a, divanî ve diğer hatlar) okuyan,
kurumda internete bağlanmadan çalışacak ücretsiz bir araç.

Kısıt: Kurumla şimdilik görüşülmüyor. Kuruma gösterilebilecek bir çıktı olana kadar yalnızca
açık kaynaklarla ve kendi imkânlarımızla çalışılacak.

Çıktı tanımı (kuruma götürülecek şey): Çalışan bir prototip ve her hat türü için ölçülmüş başarı tablosu.

İş bölümü:
- **Claude:** betikler, ölçüm kodu, veri dönüştürme, eğitim ayarları, belgeler.
- **Siz:** Mac'te çalıştırma, sayfa seçimi, transkripsiyonları doğrulama.

## Kısa plan

0. **Hazırlık:** Kraken'i Mac'e kur, bir sayfada dene, Mac'te eğitim çalışıyor mu test et.
1. **Test seti:** Her hat türünden 50–100 satır. Eğitimde hiç kullanılmaz.
2. **Modelleri ölç:** Kraken 7.1 temel modelleri, OpenITI matbu, Muharaf, htr-ottoman.
   Karşılaştırma için Azra, CHURRO, HAFITH. Çıktı: hat × model başarı tablosu.
3. **Satır bulma:** Kraken'in satır bulma modelini derkenarlı sayfalarla dene, gerekirse eğit.
4. **İlk hatta ince ayar:** En iyi çıkan modeli MAKHZAN / Muharaf / AraMS-28k ve kendi satırlarımızla eğit.
   Hedef %10'un altında hata.
5. **Hat sınıflandırıcı:** Sayfanın hattını tanıyıp doğru modele gönderen küçük bir model.
6. **Prototip:** Çevrimdışı demo. Görüntü girer; hat tanınır, satırlar bulunur ve okunur; her satıra güven puanı verilir.
7. **Kurumla görüşme:** Demo ve ölçüm tablosuyla. Kalan hatlar kurumla ve scriptott ile sırayla ele alınır.

---

## Aşama 0: Hazırlık
- Mac'in belleğini öğrenmek (8, 16 ya da 24 GB). Hangi modellerin sığacağını bu belirler.
- Kraken'i Mac'e kurmak, bir sayfada satır bulma ve okuma denemesi yapmak.
- Mac'in ekran kartında (MPS) kısa bir eğitim denemesi. Kaynaklar burada çelişiyor; denemeden bilinmez.
- Çıktı: Kurulum rehberi ve "Mac'te ne çalışıyor" notu.

## Aşama 1: Test seti (ölçüm cetveli)
- Her hat türünden birkaç sayfa, toplam 50–100 satır: Arapça nesih, Osmanlıca nesih, talik, rik'a, divanî…
- Kaynak: açık veri setlerindeki hazır transkripsiyonlu sayfalar (MAKHZAN, Muharaf, AraMS-28k,
  osmanlica.com rik'a test seti) ve herkese açık dijital yazmalar.
- Bu satırlar hiçbir zaman eğitimde kullanılmaz. Bütün modeller bunlarla ölçülür.
- Çıktı: Hat türüne göre etiketli test seti.

## Aşama 2: Mevcut modelleri ölçmek
- Adaylar: Kraken'in hazır Arapça, Farsça ve Osmanlıca modelleri; htr-ottoman; Muharaf modeli;
  OpenITI temel modeli; Azra; HAFITH. Karşılaştırma için bir küçük görüntü-dil modeli (VLM) de ölçülür.
- Çıktı: "Hangi hatta hangi model ne kadar okuyor" tablosu. Bu, kuruma gösterilebilecek ilk somut sonuç.

## Aşama 3: Satır bulma
- Derkenarlı, eğri satırlı, çapraz yazılı sayfalarda Kraken'in satır bulmasını ölçmek.
- Gerekirse satır bulma modeline ince ayar yapmak.
- Çıktı: Satır bulma başarı notu ve gerekirse ince ayarlı model.

## Aşama 4: İlk hat için ince ayar
- Aşama 2'de en iyi durumdaki ve en çok açık verisi olan hatla başlanır (büyük ihtimalle Arapça nesih).
- Açık veriler ve sizin doğruladığınız satırlarla eğitim: Mac'te, ya da saatlik kiralık bulut ekran kartında.
- Hedef: Test setinde %10'un altında karakter hata oranı.
- Basılı neşri olan eserlerde neşrin metni Waraqa ile dijitale çevrilip yazma satırlarıyla eşleştirilir.
  Böylece transkripsiyon elle yazılmaz, yalnızca kontrol edilir.
- Çıktı: İlk hat için kullanılabilir model.

## Aşama 5: Hat türünü tanıma
- Sayfaya bakıp hat türünü söyleyen küçük bir sınıflandırıcı.
- Her sayfa doğru modele yönlendirilir.
- Çıktı: Hat sınıflandırıcı ve başarı oranı.

## Aşama 6: Prototip
- Akış: yazma görüntüsü ya da PDF girer → hat tanınır → satırlar bulunur → satırlar okunur.
- Sonuçta metin ve her satır için güven puanı üretilir. Düşük puanlı satırlar düzeltmeye işaretlenir.
- Tamamen çevrimdışı çalışır.
- Çıktı: Kuruma gösterilecek demo ve ölçüm tablosu.

## Aşama 7: Kurumla görüşme
- Götürülecekler: demo, ölçüm tablosu, yol haritası.
- Önerilecekler:
  - Kurum uzmanlarının düzeltme döngüsüne katılması.
  - Kurum sunucusuna kurulum.
  - Kalan hatlar için ortak çalışma.
- İYTE scriptott ile iş birliği de değerlendirilir.

## Sonrası: Diğer hatlar sırayla
Her hat için şu döngü tekrarlanır:

1. Test setini genişlet.
2. Model okusun, uzman düzeltsin.
3. Modeli yeniden eğit.

Siyakat gibi az verili ve zor hatlar en sona kalır.

---

## İnce ayar yapılacak açık kaynak modeller (aday liste; kesin seçim Aşama 2 ölçümünden sonra)

Ana yol Kraken: ekran kartı olmadan çalışıyor, kendi verimizle eğitilebiliyor, eScriptorium'daki düzeltme
döngüsüne bağlanıyor ve Apache-2.0 lisanslı.

**Satır okuma (ana model), ince ayar adayları:**

| Model | Ne | Lisans | Rolü |
|---|---|---|---|
| Kraken 7.1 PP-OCRv6 temel modelleri (small / medium; HF: small-models-for-glam/kraken-ppocrv6-medium) | Çok dilli (Arapça, Farsça, Osmanlıca dahil), el yazısı ve basılı. Osmanlıcada %5,9–10,7 CER bildiriliyor; ölçülen metnin türü belirsiz | Apache-2.0 | 1. aday |
| OpenITI Arap harfli matbu temel modeli | Arapça, Farsça, Osmanlıca, Urduca basılı satırlarla eğitilmiş | CC0 | En çok denenmiş başlangıç noktası (htr-ottoman, RikaOCR bunun üzerine kurulu) |
| Muharaf Kraken modeli (Zenodo 14295489) | Arapça el yazması, ağırlıkla rik'a | CC BY-NC-SA | Arapça rik'a başlangıcı |
| htr-ottoman (Zenodo 10.5281/zenodo.23502722) | Osmanlıca nesih el yazması, MAKHZAN ile ince ayarlı | CC BY-NC-SA | Osmanlıca nesih başlangıcı |
| Phoenix (HF: factlogic/phoenix-arabic-manuscript-htr) | Arapça yazma için Kraken modeli, ~5M parametre; kendi testlerinde %10,7–17,9 CER | CC BY-NC-SA 2.0 | Arapça yazma başlangıcı |

**Satır bulma:** Kraken'in varsayılan satır bulma modeli (blla), kendi derkenarlı sayfalarımızla ince ayar.
Muharaf'ın satır bulma modeli (Zenodo 14295555) yedek aday.

**Yalnızca karşılaştırma ve ikinci görüş için ölçülecekler** (ana model olmaz: uydurma eğilimi var, yavaşlar,
eğitimleri ekran kartı ister):
- Azra 1-Mini 0.8B (Osmanlıca, Apache-2.0, GGUF sürümü var)
- CHURRO-3B (tarihî belgeler için görüntü-dil modeli)
- HAFITH (Arapça yazma, Apache-2.0)

**Hat türü sınıflandırıcı:** Küçük, genel amaçlı bir görüntü sınıflandırma modeli, hat etiketli sayfalarla eğitilir.

**Eğitim verisi:**
- OpenITI MAKHZAN: Osmanlıca, birçok hat türü.
- Muharaf ve AraMS-28k: Arapça nesih ve rik'a.
- Kendi düzelttiğimiz satırlar.

**Lisans notu:** NC-SA verilerle eğitilen model de NC-SA olur. Ticari olmayan bu proje ve kuruma ücretsiz
verilmesi için uygun, ama model aynı lisansla açık paylaşılmalı.

---

## İlk hat: Arapça nesih

Gerekçe:
- Ekberî eserler Arapça ve yazmalarının çoğu nesih.
- Türkiye'deki yazma koleksiyonlarında en yaygın hat.
- En çok açık veri bu hatta var: AraMS-28k, Muharaf.
- Tahkikli neşirleri var, yani neşir metnini yazma satırlarıyla eşleştirme yolu kullanılabilir.

Sıradaki hatlar:
- Osmanlıca nesih: aynı hat, aynı temel model üzerine MAKHZAN verisiyle eklenir.
- Ardından talik, rik'a, divanî.

## Veri ve model kaynakları (bulut makinesinden erişim)

- Hugging Face'ten iniyor:
  - AraMS-28k-HTR (Kraken'e hazır satırlar)
  - OttomanNLP/OpenITI-MAKHZAN-Ottoman-Lines
  - aamijar/muharaf-public
  - Kraken PP-OCRv6 temel modelleri
  - Phoenix
- Zenodo bu makineden gelen istekleri "olağandışı trafik" diye reddediyor. Zenodo'daki modeller
  (htr-ottoman, OpenITI, Muharaf Kraken modeli) Mac'ten indirilecek ya da Hugging Face kopyaları kullanılacak.

## Şu anki durum
- [x] Araştırma (rapor.md ve notlar/)
- [ ] Aşama 0: Hazırlık. Rehber hazır (`asama-0-kurulum.md`), Mac'te uygulanmayı bekliyor.
