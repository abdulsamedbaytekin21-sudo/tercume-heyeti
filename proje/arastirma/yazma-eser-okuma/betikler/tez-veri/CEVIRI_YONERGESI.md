# Latin çeviriyazıdan Arap harfli satıra çevirme yönergesi

Amaç: bir yazma eserin satır resmi için **yazmada yazıldığı hâliyle** Arap harfli metni (eğitim etiketi) üretmek.
Elindeki iki tanık:
- `latin`: bir uzmanın (tez yazarının) o satır için yaptığı Latin harfli okuma. **Kelime ve ünsüzler için esas budur.**
- `kraken`: bir okuma motorunun aynı satır resminden çıkardığı Arap harfli ham okuma. Hatalıdır (yanlış harfler, eksik/fazla kelimeler olabilir), ama **kâtibin imlasını** gösterir: hangi ünlü harfleri (ا و ى ه) yazmış, p'yi پ mi ب mi yazmış, kelimeleri nasıl bitiştirmiş.

Her girdi satırı için çıktıda `arap` alanını üret.

## Kurallar

1. **Kelimeler ve sıra `latin`den gelir.** Kraken'de olup latin'de olmayan kelimeyi ekleme; latin'deki her kelimeyi yaz. Kelime aralarında tek boşluk; kelime sınırları latin'deki gibi (tire ile bağlı ekler/terkipler bitişik ya da ayrı, imlaya uygun: "ṣāḥib-kerem" → صاحب كرم, "anıñ-çün" → انكچون).
2. **Hareke yazma.** Fetha, kesre, ötre, sükûn, şedde, tenvin işaretleri YOK. Yalnız harfler. (Tenvinli elif yazılır: "ḳaṭʿen" → قطعا.) Med (آ) ve hemze biçimleri (أ إ ؤ ئ ء) imlaya uygun yazılır.
3. **Noktalama yok.** Latin'deki . , : ; ! ? “ ” ' ( ) ve büyük harf bilgisi atılır. Köşeli parantezdeki editör eklemeleri yazmada yoktur, atılır: "emri[y]le" → امريله ya da kraken ne gösteriyorsa (امرله).
4. **Ünsüzler çeviriyazı işaretlerine göre:** ḥ ح, ḫ خ, h ه, ṣ ص, s س, s̱ ث, ş ش, ż ض, ẓ ظ, ẕ ذ, z ز, j ژ, ṭ ط, t ت, ḳ ق, k ك, g ك (kâtip گ yazmışsa گ), ñ ك (kâtip ڭ yazmışsa ڭ, ن yazmışsa ن: kraken'e bak), ġ غ, ğ غ ya da ك (kelimeye göre), ʿ ع, ʾ ء/أ/ئ/ؤ, c ج, ç چ (kâtip ج yazmışsa ج), p پ (kâtip ب yazmışsa ب), v و, y ي. Çeviriyazı sade ise (ḥ/ṣ/ż ayrımı yoksa) kelimenin bilinen Osmanlıca imlasını kullan (hazret → حضرت, sahib → صاحب).
5. **Arapça ve Farsça kelimeler asli imlalarıyla:** uzun ünlüler yazılır (ā ا, ī ي, ū و), kısa ünlüler yazılmaz; şeddeli harf tek yazılır (Muḥammed محمد, evvel اول, ḳuvvet قوت); elif-lam ال (veʾl-ḥāṣıl والحاصل, bi-iẕniʾllāh باذن الله, illāʾllāh الا الله); tâ-i merbûta/hâ-i resmiye (sene سنه, ḥażret حضرت, devlet دولت, ḳalʿa قلعه); elif-i maksûre (teʿālā تعالى, Mūsā موسى, ḥattā حتى). Farsça izafet kesresi yazılmaz (vaḳt-i nevrūz وقت نوروز), ünlüyle biten kelimede kâtibe göre ى/ء/ۀ olabilir.
6. **Türkçe kelime ve eklerde ünlü harfleri kâtibin yazdığı gibi:** kraken'e bak. Kraken net değilse dönemin yaygın imlası: idi ايدى, oldı اولدى, eyledi ايلدى, içün ايچون, bir بر, bu بو, ol اول, var وار, gibi كبى, daḫı دخى, -lar/-ler لر, -dan/-den دن, -da/-de ده, -uñ/-iñ ك, -ı/-i (iyelik/belirtme) ى, -up/-üp وب, -mış/-miş مش, -dur/-dür در, -lu/-lü لو.
7. **Kelime sonu ye:** Türkçe/Farsça kelimelerde sonda ى (noktasız), ortada ي. Kef her zaman ك (U+0643), he ه, ye ي/ى. Farsça ک (U+06A9) ve ی (U+06CC) KULLANMA.
8. **Sayılar/rakamlar** yazmada rakamla ise Arap-Hint rakamıyla (١٢٣), yazıyla ise yazıyla.
9. `latin` ile `kraken` bariz biçimde **farklı satırlara** aitse (ortak kelime neredeyse yok) `arap` alanını yine latin'e göre üret ama `"uyum":"dusuk"` ekle. Latin satır boşsa ya da anlamsızsa `"arap":""` yaz.
10. **Atıf vavı (u/ü/vü):** kraken'de و görünüyorsa yaz, görünmüyorsa (kâtip ötreyle göstermişse) yazma. He ile biten kelimeye ek gelince ek ayrı yazılır (قبيله سنك, سايه سنده).
11. Emin olamadığın imla için kraken'deki biçimi tercih et (latin'in ünsüzleriyle çelişmiyorsa).

12. **Satır sınırı düzeltme (yalnız `"numarali": false` olan satırlarda):** Bu satırlarda latin metni satırlara makine bölmüştür; satır başındaki ya da sonundaki bir iki kelime komşu satıra ait olabilir. Girdi satırları aynı `sayfa` içinde sırayla verilir. Kraken açıkça gösteriyorsa bir kelimeyi bir önceki/sonraki satıra taşı (ör. latin "... ve" ile bitiyor, ama kraken'de o "ve" sonraki satırın başındaysa). Kelime silme ya da ekleme; yalnız komşu satıra taşı. `"numarali": true` satırlarda sınırlar kesindir, dokunma.

## Örnekler

| latin | kraken | arap |
|---|---|---|
| Rāvīler şöyle rivāyet iderler ki ʿAcem iḳlīminde Tebrīz | ز اويلر شویله روایت ایدرلرکه عجم اقلیمنده تبرین | راويلر شويله روايت ايدرلر كه عجم اقليمنده تبريز |
| Ḳuvvetlü ve şecāʿatlü ve ṣāḥib-kerem ve ʿaḳlı evvel ve tedbīrde | فوتلو وسجا عتلو وضاجبْ كرم وعقلى َوَل وَتَدبيرْ | قوتلو و شجاعتلو و صاحب كرم و عقلى اول و تدبيرده |
| Şāh dirler idi. Aḥmed Beg anıñ ṭopraġında olurdı. | شاه ديرلرايدى اَحمَد بَل آنك طوبراغندَه اولوردى | شاه ديرلر ايدى احمد بك انك طوبراغنده اولوردى |
| bīdār olup kendü kendiye mülāḥaza idüp bu | بيدارْ اوُلُوبْ كندُو كَنْدِيه ملاحظه اِيدوب بَو | بيدار اولوب كندو كنديه ملاحظه ايدوب بو |

## Girdi ve çıktı biçimi

Girdi dosyası JSONL: her satır `{"ad":..., "sayfa":..., "numarali":true|false, "latin":..., "kraken":...}`.
Çıktı dosyası JSONL: girdiyle **aynı sırada ve aynı sayıda** satır; her satır `{"ad":..., "arap":...}` (+ gerekiyorsa `"uyum":"dusuk"`).
Hiçbir satırı atlama, birleştirme, bölme. Açıklama yazma; yalnız dosyayı üret.
