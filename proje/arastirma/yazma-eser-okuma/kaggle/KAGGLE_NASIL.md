# Kaggle'da deneme eğitimi: adım adım

Elinizde iki dosya var:

- `osmanlica.zip` (79 MB): eğitim ve sınama satırları, ölçüm betikleri
- `osmanlica-nesih-talik.ipynb`: çalıştırılacak defter

Bu işi bilgisayardan yapın; telefonda dosya yüklemek zor.

## 1. Hesap

1. kaggle.com'a girin, **Register** ile ücretsiz hesap açın.
2. Sağ üstte profil resmi → **Settings** → **Phone Verification**: telefon numaranızı doğrulayın.
   Bu yapılmadan ekran kartı (GPU) açılmıyor.

## 2. Veriyi yükleyin

1. Sol menüden **Create** → **New Dataset**.
2. `osmanlica.zip` dosyasını sürükleyip bırakın.
3. Başlık: `osmanlica-satirlar`. Görünürlük **Private** kalsın (varsayılan budur).
4. **Create** deyin ve yükleme bitene kadar bekleyin (birkaç dakika).

Veri tezlerden derlendiği için **herkese açık (Public) yapmayın**.

## 3. Defteri açın

1. Sol menüden **Create** → **New Notebook**.
2. Üst menüden **File** → **Import Notebook** → `osmanlica-nesih-talik.ipynb` dosyasını seçin.
3. Sağ panelde **Add Input** → **Your Datasets** → `osmanlica-satirlar` → eklemek için **+**.
4. Sağ panelde **Session options**:
   - **Accelerator**: `GPU T4 x2`
   - **Internet**: `On`

## 4. Çalıştırın

1. Sağ üstte **Save Version**.
2. **Save & Run All (Commit)** seçili olsun → **Save**.
3. Artık sayfayı da bilgisayarı da kapatabilirsiniz; Kaggle kendi sunucusunda çalıştırır.

Tahmini süre 2–5 saat. İlerlemeyi görmek için: sol altta **View Active Events** ya da defterin sayfasında
sağ üstteki sürüm numarasına tıklayın → **Logs**. Günlükte iki dakikada bir ilerleme satırı çıkar.

## 5. Sonucu bana gönderin

Bitince defterin sayfasında **Output** sekmesi:

- `SONUC.md`: eğitimden önce / sonra doğruluk tablosu. **Bana bunu gönderin** (içini kopyalayıp sohbete yapıştırmanız yeter).
- `egitim.log`: bir sorun çıkarsa bunu da gönderin.
- `osmanlica-nesih-talik.safetensors`: eğitilmiş model. İndirip saklayın.

## Sorun çıkarsa

- **"GPU quota" / ekran kartı seçilemiyor:** telefon doğrulaması yapılmamıştır (adım 1.2).
- **Defter birkaç dakikada hata verip durdu:** Logs sayfasındaki son 20–30 satırı kopyalayıp bana gönderin.
- **Veri bulunamadı hatası:** adım 3.3'te veri seti deftere eklenmemiştir.
