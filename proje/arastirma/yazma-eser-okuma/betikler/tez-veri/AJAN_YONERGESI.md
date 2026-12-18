# Yazma sayfasındaki satırları tezdeki okunuşa bağlama yönergesi

Bir yazma eserin sayfa görüntüleri ve o yazmayı Latin harfle okumuş bir tezin metni elinde. Amaç, yazma eser okuyan bir modeli eğitmek için
**satır resmi + o satırın Arap harfli metni** çiftleri üretmek. Bu çiftler eğitim verisi olacak; yanlış bir çift, eksik bir çiftten daha zararlıdır.
Emin olmadığın satırı atla.

## Elindeki dosyalar (yalnız sana verilen klasör)

- `genel_<SAYFA>.png`: sayfanın tamamı. Üzerinde renkli çerçeveler ve solunda numaraları var; her çerçeve bir "satır adayı"dır. Çerçeveleri bir
  program geometriye bakarak çizdi; hatalı olabilir (iki satırı birden kapsayabilir, satırın yarısını alabilir, kenar notunu ya da lekeyi satır sanabilir).
- `serit_<SAYFA>_<n>.png`: aynı satır adaylarının kesilmiş hâli, sekizer sekizer, solunda numarasıyla. Okumayı bunlardan yap. Çerçevenin dışı düz
  renkle boyanmıştır; komşu satırlardan taşan harf uçları görünebilir, onları yok say.
- `satir/<TEZ>_<SAYFA>_gNN.png`: her satır adayının tek başına, tam çözünürlükte resmi. Bir harfi ya da noktayı seçemediğinde bunu aç.
- `tez_metni.txt`: tezin PDF'inden çıkarılmış metnin tamamı (`=== PDF sayfa N ===` ayraçlarıyla). İçinde giriş, inceleme, çeviriyazılı metin, dipnotlar,
  dizin vardır. Çeviriyazılı metinde çoğu tezde varak işaretleri bulunur (`[12a]`, `(12b)`, `12a` gibi).

Başka klasörlere bakma, başka dosya okuma, OCR ya da başka bir okuma aracı çalıştırma. Görüntüleri Read aracıyla aç. Bir satırı daha iri görmek
için resmi PIL ile büyütüp (yalnız yeniden boyutlandırma) yalnız kendi geçici klasörüne (/tmp/ajan_TEZNO/ — başka ajanlarla ortak klasör kullanma) kaydedip açabilirsin; bunun dışında görüntü işleme yapma.
Sayfa baş aşağı ya da yan yatmış görünüyorsa hiçbir satırı etiketleme; o sayfa için `{"sayfa":"<SAYFA>","durum":"bulunamadi","not":"ters"}` yaz.

## Her sayfa için yapılacak iş

1. **Sayfanın metnini tezde bul.** Şeritlerden birkaç kelimeyi kendin oku (özel adlar, sık geçmeyen kelimeler işe yarar), bunların Latin harfli
   karşılığını `tez_metni.txt` içinde ara (Grep). Varak işaretleri ve sayfanın ilk/son satırı yeri kesinleştirmene yardım eder. Çeviriyazıda özel
   harfler olabilir (ḥ ṣ ż ṭ ḳ ġ ñ ā ī ū, â î û); aramayı kelimenin sade bir parçasıyla ya da düzenli ifadeyle yap.
   Sayfanın metnini bulamazsan o sayfa için tek kayıt yaz: `{"sayfa":"<SAYFA>","durum":"bulunamadi","not":"..."}` ve sıradaki sayfaya geç. Tahmin yürütme.
2. **Her kutu için karar ver:**
   - `"durum":"satir"`: kutu tek bir metin satırını baştan sona içeriyor ve o satırın tezdeki karşılığını kesin olarak buldun.
   - `"durum":"atla"`: bunların dışındaki her şey: iki satır birden, yarım satır, kenar notu, reddade (sayfa altındaki çengel kelime), mühür, başlık süsü,
     leke, okunamayan satır, tezde karşılığı bulunmayan satır, kâtibin kısaltmayla (tek çizgi, remiz) yazdığı kelime içeren satır, ya da emin olamadığın satır. `not` alanına tek kelimeyle nedenini yaz.
3. **`satir` olan her kutu için iki metin yaz:**
   - `latin`: o satırın tezdeki okunuşu. Tezden **aynen** al: resimdeki satırın ilk kelimesinden son kelimesine kadar. Dipnot numaralarını, varak
     işaretlerini, beyit/satır numaralarını alma. Satır sonunda bölünen kelime varsa (yarısı bu satırda, yarısı sonrakinde) kelimenin tamamını, büyük
     kısmının bulunduğu satıra yaz ve `not` alanına "bolunmus kelime" yaz.
   - `arap`: o satırın **yazmada yazıldığı hâliyle** Arap harfli metni. Kelimeleri tezden al, imlayı resimden al (aşağıdaki kurallar).
4. **Güven:** `"guven":"yuksek"` = etiketteki her kelimeyi resimde tek tek gördün ve satırın ilk ve son kelimesi kesin. `"orta"` = satırın başı ve sonu
   kesin, ortadaki bazı kelimeleri resimde seçemedin, tezdeki okunuşa güvendin. `"dusuk"` = satırın bu olduğundan eminsin ama başı ya da sonu kesin değil.
   Kararsızsan düşük olanı yaz. Güveni şişirme; bu alan sonradan denetlenecek.

## Arap harfli etiket kuralları

1. **Kelimeler tezden, imla resimden.** Tezde olup resimdeki satırda bulunmayan kelimeyi yazma (editör eklemesi, köşeli parantez içi). Resimde açıkça
   görünüp tezde olmayan kelime varsa yaz ve `not` alanına "tezde yok: ..." diye belirt, güveni en çok `orta` yap.
2. **Hareke yazma.** Fetha, kesre, ötre, sükûn, şedde, tenvin işaretleri yok; yalnız harfler. (Tenvinli elif yazılır: ḳaṭʿen → قطعا.) Med (آ) ve hemze
   biçimleri (أ إ ؤ ئ ء) kâtibin yazdığı gibi.
3. **Noktalama yok.** Nokta, virgül, tırnak, parantez, durak işareti, süs yazılmaz.
4. **Ünsüzler:** ḥ ح, ḫ خ, h ه, ṣ ص, s س, s̱ ث, ş ش, ż ض, ẓ ظ, ẕ ذ, z ز, j ژ, ṭ ط, t ت, ḳ ق, k ك, g ك (kâtip گ yazmışsa گ), ñ ك (kâtip ڭ ya da ن
   yazmışsa onu), ġ غ, ʿ ع, c ج, ç چ (kâtip ج yazmışsa ج), p پ (kâtip ب yazmışsa ب), v و, y ي. Tez sade Latin harf kullanıyorsa (ḥ/ṣ/ż ayrımı yoksa)
   harfi resimden oku.
5. **Ünlü harfleri (ا و ى ه) kâtibin yazdığı gibi:** kâtip "ḳarşu"yu قارشو yazmışsa قارشو, قرشو yazmışsa قرشو. Resimde seçemiyorsan dönemin yaygın
   imlasını kullan ve güveni `orta` yap.
6. **Kelime aralığı:** kelimeler arasında tek boşluk. Ekler ve terkipler kâtibin bitiştirdiği gibi; seçemiyorsan yaygın imla (anıñ-çün → انكچون,
   ṣāḥib-kerem → صاحب كرم). He ile biten kelimeye gelen ek ayrı yazılır (قبيله سنك).
7. **Harf biçimleri:** kef her zaman ك (U+0643); ye ortada ي, kelime sonunda noktasız ى. Farsça ک (U+06A9) ve ی (U+06CC) KULLANMA.
8. **Rakamlar** yazmada rakamla ise Arap-Hint rakamıyla (١٢٣), yazıyla ise yazıyla.
9. Atıf vavı (u/ü/vü): kâtip و yazmışsa yaz, yazmamışsa yazma.

## Çıktı

Her sayfa için `cikti_<SAYFA>.jsonl` dosyası; her kutu için bir satır, kutu sırasıyla, hiçbir kutuyu atlamadan:

```
{"ad":"<TEZ>_<SAYFA>_g01","durum":"satir","latin":"...","arap":"...","guven":"yuksek","not":""}
{"ad":"<TEZ>_<SAYFA>_g02","durum":"atla","not":"iki satir"}
```

`ad` alanı: tez numarası, sayfa adı ve kutu numarası (`g` + iki hane). Dosyayı yazdıktan sonra geçerli JSON olduğunu denetle.

Bitince kısa bir rapor ver: sayfa başına kaç kutu `satir`, kaç `atla`; sayfanın tezde hangi PDF sayfasında bulunduğu; karşılaştığın sorunlar
(kutuların niteliği, tezle yazma arasındaki farklar, okuyamadığın yerler). Olmayanı olmuş gibi yazma.
