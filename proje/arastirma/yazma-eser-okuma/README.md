# Yazma eser okuma aracı araştırması

Amaç: Arşivdeki yazma eserleri (Arapça, Osmanlıca, Farsça; nesih, talik, rik'a, divanî vb.)
internete bağlı olmadan, M2 MacBook Air'de okuyabilecek bir araç için kullanılabilecek açık kaynak işleri bulmak.

Başlıklar (notlar `notlar/` altında, bittikçe eklenir):
- Okuma motorları ve satır bulma (Kraken, eScriptorium, alternatifler)
- Hazır modeller (GitHub, Hugging Face, Zenodo)
- Veri setleri
- Osmanlıca özelinde yapılmış çalışmalar
- Benzer projeler ve M2 Mac'te çalıştırma

Sonuç raporu: `rapor.md`.

Ön bulgu: Waraqa (basılı Arapça kitaplar için OCR) yazma eserde zayıf; geliştiricisi de bunu belirtiyor.

## Okuma kontrolü (Osmanlıca bilen okuyucu için)

- `olcum/Osmanlica-yazma-okuma-kontrolu.pdf`: 95 satır, Kraken ve Fable okuması alt alta, işaretleme kutulu (yazdırılabilir).
- Canlı işaretleme sayfası (Claude sayfası): okuyucu her satırda Kraken / Fable / İkisi de / Hiçbiri seçer, düzeltme yazar; işaretler ortak kayda düşer. Sayfa kodu: `betikler/canli-sayfa/`.
