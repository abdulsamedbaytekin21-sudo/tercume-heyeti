# 17 Aralık 2026: görülmemiş Osmanlıca yazmalarda ölçüm ve eğitim ayarı sorunu

## 1. Görülmemiş Osmanlıca yazmalar (OpenITI aocp_ms_eval)

- **Kaynak:** github.com/OpenITI/aocp_ms_eval. Bu yazmalar kraken-ppocrv6 eğitim listesinde yok.
- **Model:** kraken-ppocrv6-medium, hiç ince ayar yapılmadan.
- **Satırlar:** veri setinin kendi satır bölümlemesi (ALTO) kullanıldı.
- **Ölçüm yöntemi:** `ketos test -f alto -u NFD`. Bu ölçümde hareke ve yazım farkları da hata sayılıyor.

| Yazma | Sayfa | Satır | Doğru harf |
|---|---|---|---|
| Gotha Ms. orient. A 1632 (Tarih-i Âl-i Osman) | 2 | 29 | %91,4 |
| McGill MS 40 | 2 | 23 | %89,0 |
| Leipzig Cod. Turc. 104 | 4 | 141 | %85,1 |
| SBB Diez A quart. 67 | 2 | 34 | %83,5 |
| SBB Diez A quart. 95 | 2 | 27 | %83,4 |
| SBB Schoemann V 5 | 3 | 30 | %72,6 |
| BnF Suppl. turc 984 | 1 | 24 | %67,9 |

En zayıf iki yazmanın neden zayıf kaldığı henüz incelenmedi.

## 2. İnce ayarda modelin çökmesi: sebep ve çözüm

**Belirti:** 100 satırlık kısa bir ince ayardan sonra doğrulama setindeki doğru harf oranı %87,6'dan %10–20'ye düştü.

**Yapılan denemeler:**
- Öğrenme hızını 10 kat düşürmek sonucu değiştirmedi.
- Öğrenme hızını neredeyse sıfıra indirmek de değiştirmedi.
- NFD normalizasyonu ve alfabe genişletmeyi kapatmak da değiştirmedi.

**Sebep:** ağırlıklar hiç değişmediği halde BatchNorm katmanlarının istatistikleri (running_mean/var) değişti. Bunu doğrudan karşılaştırarak gördük. Yığın (batch) 2 satır gibi çok küçük olunca bu istatistikler birkaç adımda bozuluyor ve model çöküyor.

**Çözüm:** `betikler/ketos_bn_sabit.py`. Bu betik ketos'u, BatchNorm katmanları dondurulmuş olarak çalıştırıyor.

```
python ketos_bn_sabit.py -d cpu train -i kraken-ppocrv6-medium.safetensors --resize fail -u NFD -f path -t train.txt -e val.txt -B 2 ...
```

**Doğrulama:** aynı 88 satır ve 1 tur ile doğru harf oranı %87,56'dan %87,90'a çıktı. Artık düşmüyor, artıyor.

**Hız:** bulut işlemcisinde satır başına yaklaşık 3 saniye. Tam eğitim için ekran kartı (Kaggle/Colab) ya da Mac gerekiyor.
