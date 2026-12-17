# Kaggle'da eğitim: adım adım

**Ne ile:** Kraken 7.3 (`ketos train`), temel model **kraken-ppocrv6-medium**. Eğitim BatchNorm katmanları dondurulmuş olarak yapılır (`ketos_bn_sabit.py`).

**Veri (1. aşama, nesih):** veriler indirilmez; not defteri doğrudan Hugging Face'ten alır.

| Kaynak | Eğitim | Doğrulama | Lisans |
|---|---|---|---|
| AraMS-28k-HTR (test kitapları 03, 05, 09 hariç) | 19.712 | 1.482 | CC BY-NC-SA 4.0 |
| Sîret-i Baybars (yalnız ana metin; test bölümü hariç) | 11.334 | 1.425 | Etalab 2.0 |
| **Toplam** | **31.046** | **2.907** | |

`hazirla.py` aşağıdaki satırları eler:
- 3 karakterden kısa ya da 250 karakterden uzun metinler,
- Latin harfi içeren satırlar,
- çok küçük resimler.

Ayrıca harflerin sunum biçimlerini temel harfe çevirir. Sonuçta 67 farklı karakter kalıyor.

## Adımlar

1. kaggle.com'da hesap açın, Settings → Phone verification ile telefonu doğrulayın. Doğrulama olmadan GPU ve internet açılmıyor.
2. **Create → New Notebook**, ardından **File → Import Notebook** ile `kraken-ince-ayar.ipynb` dosyasını yükleyin.
3. Sağ panelde ayarları yapın:
   - **Accelerator → GPU T4 x2** (ya da P100),
   - **Internet → On**.
4. **Run All**. Kurulum, indirme ve veri hazırlığı yaklaşık 15–20 dakika sürer, ardından eğitim başlar.
5. Bitince sağdaki **Output** bölümünden `cikti/` klasöründeki `best_*.safetensors` dosyasını indirin.

Oturumu kapatmadan bırakmak için **Save Version → Save & Run All (Commit)** seçin. Böylece tarayıcı kapansa da eğitim sürer. Bir oturum en fazla 12 saat çalışabilir.
