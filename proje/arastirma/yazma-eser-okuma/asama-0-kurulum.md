# Aşama 0: Mac'te Kraken kurulumu ve ilk deneme

Bu rehber M2 MacBook Air içindir. Komutlar Terminal'de sırayla çalıştırılır.
Komutları Kraken 7.3'ün kaynak koduna bakarak hazırladım. Henüz bir Mac'te denenmedi; hata çıkarsa
çıktıyı olduğu gibi gönderin.

## 1. Belleği öğrenin

Sol üstteki Apple menüsü → **Bu Mac Hakkında** → **Bellek** satırı. Ya da Terminal'de:

```bash
echo "$(( $(sysctl -n hw.memsize) / 1073741824 )) GB"
```

- **8 GB:** Kraken için yeterli. Görüntü-dil modelleriyle (Azra, CHURRO) karşılaştırma sınırlı kalır.
- **16 GB:** Hepsi rahat çalışır.

## 2. Python 3.12 kurun

Kraken, Python 3.10–3.14 istiyor. Mac'le gelen Python bunun için eski olabilir.
Homebrew yoksa önce https://brew.sh adresindeki tek satırlık komutla kurun. Sonra:

```bash
brew install python@3.12
```

## 3. Kraken için ayrı bir ortam açıp kurun

```bash
python3.12 -m venv ~/kraken-env
```

```bash
source ~/kraken-env/bin/activate
```

```bash
pip install kraken
```

Kurulum PyTorch'u da indirdiği için birkaç dakika sürebilir. Kontrol:

```bash
kraken --version
```

Terminali her yeni açtığınızda önce şunu çalıştırın: `source ~/kraken-env/bin/activate`

## 4. Çalışma klasörü

```bash
mkdir -p ~/yazma-deneme/sayfalar ~/yazma-deneme/cikti
```

```bash
cd ~/yazma-deneme
```

`sayfalar/` klasörüne 2–3 yazma sayfası koyun (PNG ya da JPG, mümkünse yüksek çözünürlüklü).
Farklı hatlardan seçerseniz daha iyi olur, örneğin bir nesih ve bir talik ya da rik'a sayfası.

## 5. Arap harfli hazır modelleri listeleyin ve indirin

```bash
kraken list --recognition --script Arab
```

Listede DOI numaraları görünür. İlk deneme için iki model indirin.

OpenITI Osmanlıca matbu temel modeli (araştırmada DOI'si geçiyor, içeriği doğrulanmadı):

```bash
kraken get 10.5281/zenodo.7050342
```

Osmanlıca nesih el yazması modeli (htr-ottoman):

```bash
kraken get 10.5281/zenodo.23502722
```

Her `get` komutu, modelin indirildiği klasörü ve dosya adını yazar. Bu yolu not edin.
Bir DOI bulunamazsa listeden Arapça ya da Osmanlıca bir model seçip onu indirin.

## 6. İlk deneme: satırları bul ve oku

`MODEL_YOLU` yerine 5. adımda not ettiğiniz dosya yolunu, `sayfa1.jpg` yerine kendi dosyanızı yazın.

```bash
kraken -i sayfalar/sayfa1.jpg cikti/sayfa1.txt segment -bl ocr -m MODEL_YOLU
```

- `segment -bl` satırları bulur. Kraken'in içinde gelen varsayılan satır bulma modelini kullanır.
- `ocr -m` satırları seçtiğiniz modelle okur.

Satırların nerede bulunduğunu görmek için çıktıyı PAGE XML olarak da alın:

```bash
kraken -x -i sayfalar/sayfa1.jpg cikti/sayfa1.xml segment -bl ocr -m MODEL_YOLU
```

## 7. Mac'in ekran kartıyla (MPS) deneme

Aynı komutu `-d mps` ile çalıştırıp süreleri karşılaştırın:

```bash
time kraken -d mps -i sayfalar/sayfa1.jpg cikti/sayfa1-mps.txt segment -bl ocr -m MODEL_YOLU
```

```bash
time kraken -d cpu -i sayfalar/sayfa1.jpg cikti/sayfa1-cpu.txt segment -bl ocr -m MODEL_YOLU
```

Not: Okuma (tanıma) MPS'te büyük ihtimalle çalışır. Eğitimin MPS'te çalışıp çalışmadığı konusunda kaynaklar
çelişiyor. Eğitim denemesi, Aşama 1'de test verisi hazır olunca yapılacak.

## 8. Bana gönderilecekler

1. Bellek: 8 GB mı, 16 GB mı?
2. `kraken --version` çıktısı.
3. Her sayfa için `.txt` çıktısı ve sayfanın kendisi: model ne okumuş, ne kadar doğru?
4. MPS ve CPU süreleri, varsa hata mesajları.

Bu dosyaları depoya ya da sohbete koyabilirsiniz. Telifli ya da kuruma ait olmayan, herkese açık sayfalar seçin.
