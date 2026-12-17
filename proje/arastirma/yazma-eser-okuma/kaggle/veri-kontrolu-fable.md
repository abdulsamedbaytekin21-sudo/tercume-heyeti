# Eğitim verisinin Fable 5.2 ile örneklem kontrolü (17 Aralık 2026)

**Yöntem:** eğitim listesinden rastgele 180 satır seçildi: 90 AraMS ve 90 Baybars (seed 17). Satırlar üç Fable 5.2 alt ajanına 60'ar satır olarak verildi. Her ajan satır resmini kendisi okuyup verideki metinle karşılaştırdı.

Kontrolde şunlar hata sayılmadı: hareke, hemze yazımı, ى/ي ve ة/ه farkları, noktalama, resimde gerçekten öyle yazılmış avam yazımları.

| | Doğru | Küçük hata | Büyük hata | Kayık satır | Okunamadı |
|---|---|---|---|---|---|
| AraMS (90) | 86 | 3 | 0 | 0 | 1 |
| Baybars (90) | 83 | 7 | 0 | 0 | 0 |
| **Toplam (180)** | **169 (%94)** | **10 (%5,6)** | **0** | **0** | **1** |

**Değerlendirme:**
- **Büyük hata ya da kayık satır yok.** Yani metinler resimlerle doğru eşleşmiş.
- **Küçük hataların çoğu tek harf ya da tek kelime.** Örnekler:
  - اختها yerine resimde اخذها,
  - بابب yerine باب,
  - bir "و" eksik.
- **Kırpma payı:** üç satırda resmin kenarı bir harfi ya da kelimeyi kesmiş, metin ise kelimenin tamamını içeriyor.
- **Fable'ın kendi güveni:** bu hata kararlarında Fable'ın güveni 50–75 arasında. Bir kısmı Fable'ın kendi yanlış okuması olabilir.
- **Satır başına hata oranı:** veride satır başına yaklaşık %5 küçük hata olması, ince ayar için normal kabul edilen bir düzey. Harf düzeyinde hata oranı bunun çok altında.

**Karar:** veri eğitime uygun. Okunamayan 1 parça zaten çok küçük bir kenar notu.

Ham sonuçlar bulut makinesinde, `veri/kaggle/fable/sonuc{0,1,2}.json` dosyalarında.
