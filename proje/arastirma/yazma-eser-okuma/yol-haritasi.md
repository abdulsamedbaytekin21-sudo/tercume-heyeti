# Yazma eser okuma aracı: yol haritası

Hedef: Osmanlıca, Arapça ve Farsça yazmaları (nesih, talik, rik'a, divanî ve diğer hatlar) okuyan,
kurumda internete bağlanmadan çalışacak ücretsiz bir araç.

Kısıt: Kurumla şimdilik görüşülmüyor. Kuruma gösterilebilecek bir çıktı olana kadar yalnızca
açık kaynaklarla ve kendi imkânlarımızla çalışılacak.

Çıktı tanımı (kuruma götürülecek şey): Çalışan bir prototip ve her hat türü için ölçülmüş başarı tablosu.

İş bölümü:
- **Claude:** betikler, ölçüm kodu, veri dönüştürme, eğitim ayarları, belgeler.
- **Siz:** Mac'te çalıştırma, sayfa seçimi, transkripsiyonları doğrulama.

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

## Şu anki durum
- [x] Araştırma (rapor.md ve notlar/)
- [ ] Aşama 0: Hazırlık
