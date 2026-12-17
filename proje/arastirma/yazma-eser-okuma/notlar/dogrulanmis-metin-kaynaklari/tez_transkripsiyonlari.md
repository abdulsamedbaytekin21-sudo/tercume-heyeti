# Thesis/article transcriptions of specific manuscripts as HTR ground truth (Ottoman Turkish / Arabic / Persian)

> Method note (read first): From this environment, tez.yok.gov.tr, dergipark.org.tr and acikerisim.marmara.edu.tr were refused by the network proxy (HTTP 403). nek.istanbul.edu.tr and acikbilim.yok.gov.tr did not resolve for WebFetch. **No thesis PDF could be opened.** All items below come from search-engine result pages and repository record titles and snippets. Thesis numbers (Tez No) could not be retrieved for any item, and none are given (none invented). Folio-marker presence and script/hand are confirmed only where stated. Everything else is marked "unverified". To finish verification, allow these hosts in the session network settings: tez.yok.gov.tr, acikbilim.yok.gov.tr, dergipark.org.tr, nek.istanbul.edu.tr, openaccess.marmara.edu.tr, acikerisim.*.edu.tr.

## 1. How to find such theses systematically (YÖK Tez, Açık Bilim, repositories, DergiPark; scripting, bulk lists)

### Takeaway
YÖK Ulusal Tez Merkezi is the central full-text archive (about 700k theses in 2022, roughly two-thirds open). Its mirror, **YÖK Açık Bilim (acikbilim.yok.gov.tr, DSpace, handle prefix 20.500.12812)**, plus university DSpace repositories are the practical route for search and scripting. Thesis titles in this field follow a highly regular pattern. They give the library, collection, shelfmark and folio range, e.g. "Süleymaniye Kütüphanesi Fatih bölümü 4078 numarada kayıtlı şiir mecmuası (vr. 1-30 inceleme ve metin)". Keyword and regex harvesting of titles is therefore very effective.

### Cited Findings
- YÖK describes the Ulusal Tez Merkezi as the single centre where graduate theses are offered in full text. Search summaries of YÖK press releases put the archive at about 700k theses (2022), about two-thirds full-text accessible. "Erişime açık" (author permitted) is distinguished from "erişimi kısıtlı". Exact figures are taken from the search summary, not read directly — [YÖK basın PDF "50 ulusal tez merkezi"](https://basin.yok.gov.tr:443/InternetHaberleriBelgeleri/%C4%B0nternet%20Haber%20Belgeleri/2020/50_ulusal_tez_merkezi.pdf); [YÖK basın "200 tez sayısında artış"](https://basin.yok.gov.tr:443/InternetHaberleriBelgeleri/%C4%B0nternet%20Haber%20Belgeleri/2020/200_tez_sayisinde_artis.pdf)
- No official YÖK Tez API or bulk-download terms were found. — same search; nothing found.
- YÖK Açık Bilim hosts thesis records as DSpace items with full metadata views (`?show=full`). Examples: "Fevrî Ahmed Efendi, Ahlâk-ı Süleymânî (38b-135a) (inceleme-metin)" ([handle 402219](https://acikbilim.yok.gov.tr/handle/20.500.12812/402219?show=full)) and "Mecmua-i Süleyman Faik Efendi (1b-57a) (İnceleme-metin)" ([handle 375321](https://acikbilim.yok.gov.tr/handle/20.500.12812/375321?show=full)).
- The title conventions that turn up the right theses are "inceleme-metin", "inceleme-metin-dizin", "metin-dizin", "transkripsiyonlu metin", "transkripsiyon ve değerlendirme", "metin ve değerlendirme", "tenkitli metin", "tıpkıbasım" and "vr./varak a–b". Many titles embed the shelfmark and folio range — [Marmara openaccess: Fatih 4078 vr.1-30](https://openaccess.marmara.edu.tr/entities/publication/afda8f1c-b628-4caa-8b13-31f35619e613); [Marmara: Süleymaniye 6918 vr.1a-67b](https://openaccess.marmara.edu.tr/entities/publication/814df454-3d2b-4c5d-b353-9a03a9c9b4cd); [Selçuk: Kısasü'l Enbiya (63B-127A) İnceleme-Metin-Dizin-Tıpkıbasım](https://acikerisim.selcuk.edu.tr/items/b62ea5ee-7b9e-44c8-b253-64474f607b1c)
- University repositories with relevant open theses seen in results include:
  - acikerisim.balikesir.edu.tr
  - openaccess.marmara.edu.tr and katalog.marmara.edu.tr
  - nek.istanbul.edu.tr/ekos/TEZ/*.pdf (İstanbul Ü. direct PDFs)
  - acikerisim.fsm.edu.tr
  - acikerisim.selcuk.edu.tr
  - openaccess.ahievran.edu.tr
  - acikerisim.aku.edu.tr
  - acikerisim.bartin.edu.tr
  - dspace.akdeniz.edu.tr
  - acikerisim.uludag.edu.tr
  - openaccess.hacettepe.edu.tr
  - libratez.cu.edu.tr (Çukurova)
  - acikerisim.omu.edu.tr

  Sources are the result lists of the searches cited in this file, e.g. [Balıkesir 1457](https://acikerisim.balikesir.edu.tr/xmlui/handle/20.500.12462/10971) and [Çukurova libratez](http://libratez.cu.edu.tr/tezler/13188.pdf).
- Mecmua theses often follow the MESTAP (Mecmua Sistematik Tasnif Projesi) classification, so they form a recognisable sub-corpus with standard metadata — [Ahi Evran: Atatürk Kitaplığı Bel Yz K 0340 ve Millî Kütüphane 06 Hk 3661 … MESTAP'a göre tasnifi](https://openaccess.ahievran.edu.tr/xmlui/handle/20.500.12513/5693)
- A Hugging Face dataset "ytc-10k" surfaced for YÖK thesis queries. Its content was not inspected — [HF ozefe/ytc-10k](https://huggingface.co/datasets/ozefe/ytc-10k)
- For Arabic-language works (İlahiyat), the relevant keyword is "tahkik" / "tahkikli neşir". ISAM's guide states a tahkik may be based on a single surviving copy. The ISAM İTNES rules are the common standard — [İSAM Tahkikli Neşir Kılavuzu (search snippet)](https://www.isam.org.tr/uploads/659557248c20f.pdf); [Tahkik dergisi (Zenodo community)](https://zenodo.org/communities/tahkik/about)

### Inferences
- **Practical pipeline (not verified, because the hosts were blocked):**
  1. Harvest acikbilim.yok.gov.tr metadata. DSpace normally exposes OAI-PMH at `/oai/request` and a REST/discovery search; verify once the host is allowed.
  2. Regex-filter titles for library and collection names (Süleymaniye, Fatih, Esad Efendi, Hamidiye, Atıf Efendi, Ali Emiri, Hacı Selim Ağa, Nuruosmaniye, Köprülü, Ragıp Paşa, Konya, Manisa, İnebey, Kastamonu), shelf numbers ("\d+ numara"), folio ranges ("\d+[ab]-\d+[ab]", "vr.") and "tıpkıbasım".
  3. Cross-check each candidate on tez.yok.gov.tr for "İzinli" (PDF downloadable) status.
  4. Download the PDFs and parse the folio markers.
- YÖK Tez's own search form (Tez Adı / Konu / Dizin, Tez Türü, Üniversite, Enstitü, Anabilim Dalı, İzin durumu, year range) is session/JSP based. Scraping would be brittle and its terms should be respected; going through Açık Bilim or OAI is cleaner.
- Theses with a folio range in the title are the strongest candidates: the range almost always mirrors the folio-based transcription.

### Gaps
- No official API or bulk export for YÖK Tez found. Açık Bilim OAI-PMH availability not confirmed (host blocked).
- Exact current (2026) thesis counts not confirmed.
- Content of ytc-10k unknown.

## 2. Concrete candidate theses/articles (manuscript-specific transcriptions)

### Takeaway
About 40 candidates were identified. The strongest for HTR alignment are those with a TÜYEK-portal library shelfmark, a folio range in the title and a single base copy. Examples include Süleymaniye Yazma Bağışlar 1457, Fatih 4078, Atıf Efendi 2254, Esad Efendi 3424/3375/3301, Hamidiye 1186, Fatih 4206, Millet Ali Emiri Tarih 396/206 and Konya copies. Coverage is rich for **mecmua/divan (talik/nesih)** and for **tarih (Ali Emiri Tarih)**. It is thin for **rik'a ders notları, siyakat and divanî**: no thesis was found that transcribes a TÜYEK-library rik'a lecture notebook or siyakat ledger. Tez No, open-PDF status and hand are unverified for nearly all items.

### Cited Findings

**A. Strong candidates: TÜYEK-library copy, single base copy, folio range given**

1. **Merve Yapıcı**, "Süleymaniye Kütüphanesi 1457 numarada kayıtlı mensur mecmua (İnceleme-Metin)", Balıkesir Ü. SBE, YL, 2020.
   - Manuscript: Süleymaniye, Yazma Bağışlar 1457. 95 folios, eight risales, prose. The work treated is Zafer-nâme-i Nûşi'r-revân, and archery terms are also covered.
   - **Part 2 gives the text in both new and old (Arabic) script.**
   - Open access in the Balıkesir repository. Hand: not stated in snippet.
   - Sources: [Balıkesir handle 10971](https://acikerisim.balikesir.edu.tr/xmlui/handle/20.500.12462/10971); [alt. record](https://acikerisim.balikesir.edu.tr/items/ba402048-8188-4d23-a3b4-e5bba7c6e176); [RTEÜ article on the Zafer-nâme in 1457](https://dergipark.org.tr/tr/pub/turkded/article/1068255)
2. "Süleymaniye kütüphanesi fatih bölümü 4078 numarada kayıtlı şiir mecmuasının (vr. 1-30 inceleme ve metin)", Marmara Ü. Manuscript: Süleymaniye, Fatih 4078. Author, year and hand unverified — [Marmara openaccess](https://openaccess.marmara.edu.tr/entities/publication/afda8f1c-b628-4caa-8b13-31f35619e613)
3. "Süleymaniye Kütüphanesi Fatih bölümü 4078 numarada kayıtlı şiir mecmûası (25a-50b) (inceleme-metin-çeviri)", Marmara Ü. Same manuscript as item 2; together they give a continuous range, and this one adds a translation — [Marmara openaccess](https://openaccess.marmara.edu.tr/entities/publication/3348a22e-612a-4f15-b633-473b7fdd7e31)
4. "Süleymaniye Kütüphanesi 6918 No'lu Şiir Mecmuası vr.1a-67b (İnceleme-metin ve MESTAP'a göre tasnifi)", Marmara Ü. The collection prefix for 6918 is not in the title — verify — [Marmara openaccess](https://openaccess.marmara.edu.tr/entities/publication/814df454-3d2b-4c5d-b353-9a03a9c9b4cd)
5. **Bahar Yılmaz**, Süleymaniye Atıf Efendi 2254 şiir mecmuası, varak 99b-144a transcribed, Cumhuriyet Ü. Title and year are from a search summary; unverified — [search result listing via Marmara/Açık Bilim](https://acikbilim.yok.gov.tr/handle/20.500.12812/608821)
6. "Mecmû'a-i Kasâ'id", Süleymaniye Es'ad Efendi 3424, varak 91b-126a, transkripsiyonlu metin ve inceleme, Cumhuriyet Ü. Author and year unverified — [Açık Bilim record (search summary)](https://acikbilim.yok.gov.tr/handle/20.500.12812/608967?show=full)
7. "Mecmû'a-i Eş'âr", Süleymaniye Hamidiye 1186, varak 50b-120a, Marmara Ü. Author and year unverified — [Marmara openaccess (search summary)](https://openaccess.marmara.edu.tr/entities/publication/c3d256a9-a428-4d65-be35-4b833c687e75)
8. "Mecmua-i Süleyman Faik Efendi (1b-57a) (İnceleme-metin)", YÖK Açık Bilim. Süleyman Faik Efendi is an early 19th-c. author, so this is a possible late-period hand (rik'a/talik?), unverified. Library and shelfmark not in the snippet — [Açık Bilim 375321](https://acikbilim.yok.gov.tr/handle/20.500.12812/375321?show=full)
9. **Büşra Topuz**, "Fevrî Ahmed Efendi, Ahlâk-ı Süleymânî (38b-135a) (inceleme-metin)", 2019, advisor Rıdvan Canım. The work is also known as Münşeat-i Süleymani, so the genre is münşeat-adjacent. Based on Süleymaniye manuscripts and includes a critical edition (tenkitli), so it may be multi-copy — [Açık Bilim 402219](https://acikbilim.yok.gov.tr/handle/20.500.12812/402219?show=full)
10. "Süleymaniye yazma eser kütüphanesi; Esad Efendi koleksiyonu 3375 numaralı mecmua (değerlendirme ve çeviri metin)", Marmara Ü.
    - Münşeat: mostly correspondence with European states, Russia and Eastern states.
    - "Çeviri metin" suggests the source may be Persian/Arabic, so check whether a transliteration is given — [Marmara openaccess](https://openaccess.marmara.edu.tr/entities/publication/7ca31a9b-9a81-4476-89a3-1ad82887764f)
11. Münşeât thesis on Süleymaniye Esad Efendi 3301, Ondokuz Mayıs Ü., 2022. Contains a "çeviri ve inceleme" of the letter texts. The source text's language and hand are not stated — [OMÜ açık erişim PDF](https://acikerisim.omu.edu.tr/bitstreams/fefcf51a-db37-4029-a78a-552be4c82dad/download)
12. Thesis on "Hikâyet-i Zuhûr-ı Âl-i Osmân", İstanbul Ü. (dil incelemesi-metin-dizin). Five copies exist; the **complete single copy Süleymaniye Fatih 4206 was used**. Open PDF on nek.istanbul.edu.tr — [İÜ TEZ 60618](https://nek.istanbul.edu.tr/ekos/TEZ/60618.pdf)
13. Thesis, İstanbul Ü. (inceleme-metin-dizin type): "Süleymaniye 00926 numaralı nüshanın **40a-79b varakları** esas alınıp metin transkripsiyon işlemine başlandı". The work is described as a Sıhhat/health text; the title and collection prefix are unverified — [İÜ TEZ 53583](https://nek.istanbul.edu.tr/ekos/TEZ/53583.pdf)
14. "Terceme-i Tezkireti'l-Kehhâlîn (Giriş-İnceleme-Metin-Dizin)" (ophthalmology). Uses Süleymaniye İzmir 439 as main base — [Açık Bilim 584491](https://acikbilim.yok.gov.tr/handle/20.500.12812/584491)
15. "Zafer-nâme-i Ali Paşa (transkrip ve değerlendirme)", YL, Yeniçağ Tarihi. **Tek nüsha: Millet Kütüphanesi Ali Emiri Tarih 396** (Elvendzâde Ali Paşa, 1583 Safavid campaign) — [Açık Bilim 27135](https://acikbilim.yok.gov.tr/handle/20.500.12812/27135?show=full)
16. "Ahmed Bahaüddin Efendi tarihi (1a-143b varak): (transkripsiyon ve değerlendirilme)", Marmara Ü. Manuscript: **Millet, Ali Emiri Tarih (AEtrh) 206** — [Marmara openaccess](https://openaccess.marmara.edu.tr/entities/publication/008d27a7-c0fa-4b87-967e-812271056aec)
17. "Enverî târîhi: Üçüncü cild (Metin ve değerlendirme)". Base: Ali Emirî 67/1 (presumably Millet; verify) — [Açık Bilim 175580](https://acikbilim.yok.gov.tr/handle/20.500.12812/175580)
18. "Tarih-i muhasara-i Niş ve feth-i Adakale (1737) (transkripsiyon ve değerlendirme)" and "Tarih-i Emniye'nin transkripsiyonu ve değerlendirilmesi". Manuscripts and shelfmarks not in the snippet — [Açık Bilim 684602](https://acikbilim.yok.gov.tr/handle/20.500.12812/684602); [Açık Bilim 750326](https://acikbilim.yok.gov.tr/handle/20.500.12812/750326)
19. "Kısasü'l Enbiya (63B-127A) İnceleme-Metin-Dizin-Tıpkıbasım", Selçuk Ü., YL, 2022. Based on a Konya copy dated 1528 per the search summary. **Includes facsimile.** — [Selçuk açık erişim](https://acikerisim.selcuk.edu.tr/items/b62ea5ee-7b9e-44c8-b253-64474f607b1c)
20. Mecmua thesis on **Konya (Bölge Yazma Eserler) 8358** mecmua: transcription plus introduction, Afyon Kocatepe Ü. Open PDF — [AKÜ PDF](https://acikerisim.aku.edu.tr/server/api/core/bitstreams/44347226-9b1e-433b-8354-04663de56139/content)
21. Mecmua thesis on **Millet Ali Emîrî Manzum 554**, FSM Vakıf Ü. (transcription plus MESTAP) — [FSM PDF](https://acikerisim.fsm.edu.tr/server/api/core/bitstreams/7ca4a478-350a-4927-84e6-7686676f66b0/content)

**B. Divan / Persian (talik, nesta'lik) — multi-copy critical editions with an identifiable base or sigla**

22. Thesis on Saida's Persian divan, İstanbul Ü. Eight copies located, five used. **Millet Ali Emiri Farsça 362 = nüsha A** — [İÜ TEZ ET002073](https://nek.istanbul.edu.tr/ekos/TEZ/ET002073.pdf)
23. Critical text of Sultan II. Osman's Persian divançe, Divan Edebiyatı Araştırmaları Dergisi 21 (2018), pp. 161-234. Three copies, incl. **Ali Emiri Manzum 322** (newest and most extensive) — [DergiPark PDF](https://dergipark.org.tr/en/download/article-file/3169869)
24. **Saadet Karaköse**, Nev'îzâde Atâyî Dîvânı, tenkitli metin (doktora). Five copies; **ana nüsha Atıf Efendi 2086** — [silo.tips copy](https://silo.tips/download/nev-zade-atay-dvani)
25. Lebîb Dîvânı (doktora; later Kültür Bakanlığı e-book). Uses Ali Emîrî Manzum 381, 382, 234/1. One copy has missing pages — [Kültür Bakanlığı e-kitap PDF](https://i.tmgrup.com.tr/fikriyat/ebooks/lebb-dvni-1570115050028.pdf)
26. Yârî Dîvânı (Ahmed Yârî), TÜYEK e-kitap. **Millet Ali Emîrî Farsça 443**, 39 folios. Whether a facsimile is included is unverified — [ekitap.yek.gov.tr PDF](https://ekitap.yek.gov.tr/Uploads/ProductsFiles/09c3961f-0d84-4699-a992-89995ead2501.pdf)
27. Tuhfetü'l-İhvân (Bosnalı İntizâmî), TÜYEK e-kitap. Based on the Ali Emiri copy, whose scattered folios were reordered; gaps filled from another copy — [ekitap.yek.gov.tr PDF](https://ekitap.yek.gov.tr/Uploads/ProductsFiles/10b13bb4-97f2-484d-831c-c84118c99cdb.pdf)
28. Article on Persian münşeat mecmuas in Süleymaniye Esad Efendi: 193 münşeat mecmuas, 33 in Persian. One is described as **text in legible nesta'lik with headings in talik**. A catalogue, not a transcription, but useful for picking nesta'lik targets — [İslam Tetkikleri Dergisi](https://iupress.istanbul.edu.tr/en/journal/itd/article/suleymaniye-yazma-eser-kutuphanesi-esad-efendi-koleksiyonunda-bulunan-farsca-munseat-mecmualari)
29. İbrahim Gülşenî, Persian Dîvân. Carefully prepared copy **Süleymaniye Fatih 3866**, by his slave-scribe Hamza b. Abdullah. A 1996 Selçuk Ü. doktora (Mehmet Akay) is cited; whether it contains the full text is unverified — [TEİS: İbrahim Gülşenî](https://teis.yesevi.edu.tr/madde-detay/ibrahim-gulseni)

**C. Nesih / religious (mevlid, ilmihal, kısas, tefsir) and Arabic tahkik**

30. Tenvîrü'l-Ḳulûb (İnceleme-Metin-Dizinler), İKSAD book (thesis-derived?). **Süleymaniye Şazeli Tekkesi** copy, **harekeli nesih**, H.1177/1763-64, 74 folios of 9 lines (ilmihal-type) — [İKSAD PDF](https://iksadyayinevi.com/wp-content/uploads/2023/12/TENVIRIL-%E1%B8%B2ULUB-Inceleme-Metin-Dizinler.pdf)
31. E. Özkan, "Dervîş, Mevlîdü'n-Nebî (inceleme-metin-dizin)", Bartın Ü., 2019. Mevlid, transliterated with an index; manuscript not in the abstract — [Bartın açık erişim](https://acikerisim.bartin.edu.tr/entities/publication/536101ff-9a62-4c1b-a1f6-3dd66b5e11d8)
32. "Kısasü'l-Enbiyâ tercümesi (Giriş-inceleme-metin-sözlük) (Varak: 189a-236b)", İstanbul Ü., YL. Süleymaniye copies are discussed; the London copy is called oldest and best, so the base may be non-TÜYEK. Verify — [Açık Bilim 173562](https://acikbilim.yok.gov.tr/handle/20.500.12812/173562); [İÜ TEZ 53414](https://nek.istanbul.edu.tr/ekos/TEZ/53414.pdf)
33. "Kadıoğlu'nun manzum Kısas-ı Enbiyâ'sı (1b-181b) (inceleme-metin)", FSM Vakıf Ü. Two copies; M base, corrected by A (library unverified) — [FSM record](https://acikerisim.fsm.edu.tr/items/a76fc0dc-6342-46fb-a605-afb83ce27901)
34. Mızraklı İlmihal manuscripts article (2024, ISAM-indexed journal). Konya Bölge Yazma Eserler copy **BY0000010469** compared with others — [isamveri PDF](https://isamveri.org/pdfdrg/G00075/2024_40/2024_40_YALCINKAYA.pdf)
35. Trabzon İlahiyat Dergisi article: tahkik and translation of a Salâhî commentary on Sûrat al-Fâtiḥa. **Single copy, Süleymaniye Hz. Nasuhi Dergâhı collection.** Arabic-script edited text — [DergiPark PDF](https://dergipark.org.tr/en/download/article-file/5126967)
36. Tahkik journal article: Arabic text whose only identifiable copy is **Süleymaniye Hasan Hüsnü Paşa 6480** (from fol. 8b). Arabic-script edition — [DergiPark PDF (search summary)](https://dergipark.org.tr/tr/download/article-file/5223576)
37. Tahkik 5/1 (2022), pp. 377-457: edition of a Halhâlî text using several Süleymaniye copies incl. **Yazma Bağışlar 2099**; İTNES. Multi-copy — [DergiPark PDF (search summary)](https://dergipark.org.tr/en/download/article-file/2236698)
38. Hamidiye 1206 "Mecmû'a-i Mekâtib (Münşeât)" article. Copied in **nesih** under Ahmed III; gives an index of the letters; full transcription unverified — [Adıyaman Ü. SBE Dergisi PDF](https://dergipark.org.tr/tr/download/article-file/1084385)

**D. Outside TÜYEK-listed libraries (useful but lower priority)**

39. "Revan 1956 numaralı Kanuni devri Muhâberat mecmuası (değerlendirme ve metin)", FSM Vakıf Ü., 2017. Latin transliteration compared with Feridun Bey Münşeatı. Topkapı Revan collection, not TÜYEK — [FSM](https://acikerisim.fsm.edu.tr/items/0b237c77-8582-4d43-80e2-e69429f2ad2c)
40. Nuri Tarihi thesis, İstanbul Ü. Tarih. Base: İÜ Nadir Eserler TY 5996 (not TÜYEK); other copies including the autograph compared — [İÜ TEZ 48403](https://nek.istanbul.edu.tr/ekos/TEZ/48403.pdf)
41. Atatürk Kitaplığı Bel Yz K 0340 and Bel_Yz_K0352 mecmua transcriptions (Ahi Evran Ü., MESTAP). İBB Atatürk Kitaplığı, not TÜYEK — [Ahi Evran 5693](https://openaccess.ahievran.edu.tr/xmlui/handle/20.500.12513/5693); [Ahi Evran K0352](https://openaccess.ahievran.edu.tr/items/04f67a4d-1249-4d3c-bd36-9ef3d3c749d2)
42. Mühimme defteri transcription theses: Erciyes YL; Beykent "2 numaralı Mühimme Defteri (963/1555)"; Bitlis Eren "99 numaralı mühimme defteri (1-90)".
    - BOA (Devlet Arşivleri) holdings, not TÜYEK, but a large divanî/kırma corpus.
    - The Erciyes thesis follows BOA's published mühimme transcription conventions. The Beykent register mixes siyakat and sülüs.
    - Sources: [Erciyes PDF](https://abis-files.erciyes.edu.tr/avesis/d2b37312-9abe-45eb-8b63-fd268494eb13?AWSAccessKeyId=CK5ZV1K8ZFAF1OGUCKYR&Expires=1790506365&Signature=uSNC6FC56bF2N%2FB5uKq8wSFA4R8%3D); [Beykent](https://earsiv.beykent.edu.tr/items/2dbbfd19-dbee-4561-862b-ec9c2a1b5c7c); [BEÜ 429291](https://bevis.beu.edu.tr/tezler/429291)
43. Siyakat:
    - KTÜ Karen dergisi 2017 3/4, pp. 193-219: transcription of two siyakat ledgers, one on palace kitchen expenses. Archive not stated in the snippet — [KTÜ PDF](https://ktu.edu.tr/dosyalar/karendergi_4401d.pdf)
    - Risale-i Felekiyye (Persian siyakat manual), original in **Süleymaniye Ayasofya 2756**, published by Walter Hinz (1952) — [Binark, Osmanlı Belgelerinde Siyakat Yazısı (search snippet)](https://idoc.pub/documents/osmanl-belgelerinde-siyakat-yazisi-vylyrm9ezqnm)
    - Binark 1994 reference monograph — [turuz.com PDF](https://turuz.com/storage/Turkologi-3-2020/8833-Osmanli_Belgerinde_Siyakat_Yazisi-Ismet_Binark-1994-290.pdf)
44. Münşeât-ı 'Osmâniye (İnceleme-Metin), Emine Gök, Çukurova Ü., 2020. **Based on the 1294 printed edition**, not a manuscript, so it is a candidate for the "printed + manuscript" track, not for HTR — [Çukurova libratez 13188](http://libratez.cu.edu.tr/tezler/13188.pdf)

**Transcription conventions**
- An Erciyes mühimme thesis sets out marks for uncertain, illegible and blank readings, following BOA's mühimme publication conventions — [Erciyes PDF](https://abis-files.erciyes.edu.tr/avesis/d2b37312-9abe-45eb-8b63-fd268494eb13?AWSAccessKeyId=CK5ZV1K8ZFAF1OGUCKYR&Expires=1790506365&Signature=uSNC6FC56bF2N%2FB5uKq8wSFA4R8%3D)
- A proposal for "geri dönüştürülebilir (reversible) transkripsiyon" exists, i.e. a transliteration designed to be convertible back to Arabic script — [docplayer: Osmanlıca metinlerin transkripsiyonunu yeniden düşünmek](https://docplayer.biz.tr/56572933-Osmanlica-metinlerin-transkripsiyonunu-yeniden-dusunmek-geri-donusturulebilir-transkripsiyon.html)

### Inferences
- Folio markers: every thesis whose title carries a folio range (items 2–9, 13, 16, 19, 32, 33) almost certainly transcribes folio by folio. Turkish practice usually inserts markers like [12a] or /12b/ in the text, but **this could not be confirmed from any PDF**. Facsimile ("tıpkıbasım") is confirmed only where the title says so (items 19, Fal-name below).
- "Fal-name inceleme-metin-söz dizini-tıpkıbasım" is another title with a facsimile; manuscript not identified — [Açık Bilim 275161](https://acikbilim.yok.gov.tr/handle/20.500.12812/275161?show=full)
- Multi-copy critical editions (items 22–25, 37) give an eclectic text: readings from other copies are mixed in, so they need the apparatus to reconstruct the base copy. Single-copy theses (items 1, 12, 15, 35, 36) and theses with a declared base copy are preferable.
- Hand distribution (inference from genre and period, unverified):
  - mecmua and divan copies: mostly talik/nesih
  - Ali Emiri Tarih theses (items 15–18): likely talik/nesih
  - mühimme: divanî/kırma
  - Late-Ottoman rik'a (lecture notes, letters) is under-represented in thesis editions of TÜYEK-library manuscripts. Rik'a ground truth may need to come from other sources, e.g. tıpkıbasım publications or archive document editions.
- Usable volume is large. Mecmua theses alone, often per Süleymaniye shelfmark and folio range, likely number in the hundreds; the count is not verified.

### Gaps
- Tez No, year, author and open/izinli status are unverified for most items (YÖK Tez blocked).
- Hand/script is stated only for items 28, 30 and 38.
- No thesis found transcribing:
  - a Darülfünun / medrese **rik'a lecture notebook** (takrir) held in a TÜYEK library;
  - a **siyakat ledger** held in Süleymaniye or another TÜYEK library;
  - **divanî ferman** copies held in TÜYEK libraries. Fermans are mostly in BOA or Topkapı.

## 3. Folio markers, facsimiles, Arabic-script editions and existing HTR alignment projects

### Takeaway
Thesis transliterations are Latin-script with diacritics and are not directly usable as Arabic-script ground truth. Exceptions exist:
- some theses print an "eski harfli metin" (Arabic-script text), e.g. Balıkesir Yazma Bağışlar 1457;
- İlahiyat tahkik editions are in Arabic script, but they are normalised and vocalised editorial texts rather than diplomatic transcriptions.

Existing Ottoman HTR efforts are small:
- Transkribus public models: OttomanTurkish_generic, CER 11.6% on its validation set; Print v2, CER 7.6%;
- the Digital Ottoman Corpora periodical models;
- CHURRO's Osman Agha dataset: 243 images of one 18th-c. manuscript, page-level aligned Arabic-script transcription;
- a Sabancı thesis on line segmentation;
- an İYTE DBB lab platform aiming at open HTR models for rik'a, nesih, talik and other scripts.

No project was found that systematically aligns YÖK thesis transcriptions with TÜYEK images.

### Cited Findings
- **Arabic-script text in a thesis:** in the Balıkesir 1457 mensur mecmua thesis, "İkinci bölümde eserin yeni ve eski harfli metni yer alıyor" — [Balıkesir](https://acikerisim.balikesir.edu.tr/xmlui/handle/20.500.12462/10971)
- **Arabic tahkik on a single copy** is accepted practice (ISAM guide); items 35–37 are Arabic-script editions of Süleymaniye manuscripts — [İSAM kılavuz](https://www.isam.org.tr/uploads/659557248c20f.pdf); [Trabzon İlahiyat](https://dergipark.org.tr/en/download/article-file/5126967)
- **Transkribus OttomanTurkish_generic:** handwritten and printed data in Arabic-Persian script. Validation CER 11.6%. Handwritten training data is mostly a poetry "Mecmua", Keşfî's poetry, and some travelogues and correspondence. Described as an auxiliary model — [Transkribus model page](https://www.transkribus.org/models/ottoman-turkish-generic)
- **Transkribus OttomanTurkish_Print_v2:** 248,083 words, 37,866 lines, 642 training pages, validation CER 7.6%. Print v1, from Digital Ottoman Corpora, CER 7.2% — [Print v2](https://www.transkribus.org/models/ottomanturkish-print-v2); [Print 1](https://www.transkribus.org/models/ottoman-turkish-print); [Digital Ottoman Corpora HTR](https://www.digitalottomancorpora.org/htr)
- **Kirmizialtın & Wrisley, DHQ 16(2) 2022:** HTR on two early-20th-c. periodicals (Hakkı Tarık Us collection), CER 9.84% and 9.69%. The models output **Latin script** (transliteration) — [NYU archive PDF](https://archive.nyu.edu/bitstream/2451/63909/2/Kirmizialtin_Wrisley_AutomatedTranscription.pdf); [arXiv 2011.01139](https://arxiv.org/pdf/2011.01139)
- **Tekgürler (2021), "Ottoman Transkribus":** HTR+ for 18th–early-19th c. bureaucratic documents, early stage; about 30–100 pages of ground truth per training cycle reported in a related paper — [hcommons](https://hcommons.org/deposits/item/hc:39041/); [academia.edu "Experiences … in Various Scripts"](https://www.academia.edu/78034466/Ottoman_Transkribus_Experiences_of_HTR_Model_Training_for_Ottoman_Turkish_in_Various_Scripts)
- **CHURRO (arXiv 2509.19768, 2025):** claims the first public Ottoman Turkish HTR dataset, "Osman Agha": 243 images of an 18th-c. Ottoman manuscript with Arabic-script transcription aligned at page level — [arXiv](https://arxiv.org/pdf/2509.19768)
- **Seçilay Kutal, Sabancı Ü. thesis "Automated text line segmentation for Ottoman manuscript transcription":** 40 manually and 110 automatically labelled pages, shared for research; a 199-line Ottoman set used for recognition evaluation — [Sabancı PDF](https://research.sabanciuniv.edu/id/eprint/53621/1/10548542.pdf)
- **İYTE Dijital Beşeri Bilimler ve Yapay Zekâ Lab:**
  - platform ("scriptott", per search summary) aiming at open-source HTR models for Rika, Nesih, Talik and six other scripts;
  - kraken-based line segmentation plus manual polygon editor;
  - each labelled line feeds an open HTR training set.

  Name and details are from the search summary and were not opened directly — [dbb.iyte.edu.tr](https://dbb.iyte.edu.tr/)
- **Printed Ottoman OCR:**
  - Atakan Kurt, İÜ-Cerrahpaşa thesis: the Osmanlica.com model reported 96% character accuracy;
  - Demir & Özkaya 2024: YOLO-based character recognition on printed documents;
  - DAS 2024 paper on ULAKBİM Aperta.

  Sources: [JESD article](https://dergipark.org.tr/en/pub/jesd/article/1383926); [Aperta DAS-2024](https://aperta.ulakbim.gov.tr/api/files/bf9df870-497c-4f8b-b592-972eeedd6f92/DAS-2024.pdf)
- A DergiPark article notes there is no open rik'a character dataset; its rik'a characters were hand-selected — [IJAEPS 2021 33(4)](https://dergipark.org.tr/en/download/article-file/1607142)
- Related Arabic-script HTR datasets and tools:
  - HisTR (historical Turkish NER, Perso-Arabic script, no image transcription) — [arXiv 2501.04828](https://arxiv.org/pdf/2501.04828)
  - label-error detection for Arabic-script HTR datasets — [arXiv 2601.16713](https://arxiv.org/pdf/2601.16713)
  - Muharaf writer identification (includes some Ottoman pages) — [arXiv 2604.22515](https://arxiv.org/pdf/2604.22515)

### Inferences
- **Conversion risk:** Latin transliteration loses information needed for an Arabic-script target:
  - ambiguous vowels and long vowels;
  - elif/hemze, ك vs ڭ vs گ;
  - Persian izafet, and orthographic variants of the copy (e.g. defective spellings).

  Back-conversion will need a dictionary-based Ottoman orthography model plus human checking. Alternatively, train a Latin-output model (as Kirmizialtın & Wrisley did), or use theses that print the eski harfli metin, or Arabic tahkik editions.
- Arabic tahkik editions normalise orthography and add vocalisation and punctuation, so they are not diplomatic. Character-level alignment to the image will need tolerance or cleaning.
- Line-level alignment is not available from theses: verse is easy, one beyt per line, but prose is not. Folio/page-level alignment is realistic. Line-level ground truth needs forced alignment or manual segmentation, e.g. kraken/eScriptorium or Transkribus text-to-image.
- Divan/mecmua verse theses (talik/nesih) are probably the cheapest high-quality starting point. Each beyt maps to a visible line or hemistich pair, and folio ranges are usually in the title.

### Gaps
- No direct quotation of folio-marker format from any thesis (PDFs not reachable). The share of theses that include facsimiles is unmeasured; only titles with "tıpkıbasım" are confirmed.
- No Turkish project found that aligns YÖK thesis transcriptions to manuscript images for HTR.
- İYTE platform name, dataset licence and release status not verified.
- Transkribus Ottoman handwritten models beyond OttomanTurkish_generic, e.g. rik'a- or divanî-specific public models, were not found.
