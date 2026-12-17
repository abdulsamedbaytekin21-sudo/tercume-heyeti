# Open datasets for Arabic-script manuscript HTR and layout (Arabic, Persian, Ottoman Turkish), Dec 2026

Method note: direct fetches of huggingface.co, zenodo.org and arxiv.org failed in this environment (DNS blocked). Facts from those hosts come from search-result snippets, or from GitHub READMEs that could be fetched (github.com worked). Items marked UNVERIFIED should be checked on the primary page before use.

## 1. Historical Arabic manuscript datasets (line transcription and layout)

### Takeaway
As of late 2026 there are four main open sources of historical Arabic manuscript line data: AraMS-28k (28.6k lines), Muharaf (36k lines), the NAKBA 2026 Omar Al-Saleh memoir data (about 18k lines) and RASAM 1+2 (11.3k Maghribi lines). Almost all of them are NC (non-commercial) or research-only. RASAM (Apache 2.0) and TariMa (CC BY 4.0) are the clear exceptions that allow commercial use.

### Cited Findings
**AraMS-28k (2026)**
- 14 books, 3,043 pages, 28,600 lines (27,971 main-text and 629 margin lines; 189 margin lines with an insertion anchor). The scripts are Naskh, Ruq'ah and Maghrebi hands plus one lithographed volume. License CC BY-NC-SA 4.0. Splits are by book: 9 train, 2 val, 3 test. Line records are JSON with bbox/polygon, `gt_raw`, `gt_normalized`, a `gemini_raw` field and a confidence value. PAGE XML is not mentioned. Downloads are on HF (`Archatext/AraMS-28k`, `Archatext/AraMS-28k-HTR` for line crops) and there are HATFormer checkpoints at `Archatext/hatformer-arams28k`. The DATASHEET warns that reference transcriptions taken from modern critical editions may carry their own copyright — [GitHub ArchaText/AraMS-28k-Dataset](https://github.com/ArchaText/AraMS-28k-Dataset)
- Paper arXiv 2608.26921 (27 Aug 2026). The subject areas are medicine, fiqh, philosophy and theology. Zenodo DOIs are 10.5281/zenodo.22095333 (full) and 10.5281/zenodo.21499649 (HTR crops) — [arXiv 2608.26921](https://arxiv.org/abs/2608.26921)
- Discrepancy: an HF mirror gives the HTR subset as 27,969 lines (19,739 / 1,486 / 6,744), while the paper says 28,600 — [HF TheSeniorTeam collection](https://huggingface.co/datasets/TheSeniorTeam/Arabic_Manuscript_Collection_Dataset)
- The companion RefLAM paper describes the annotation pipeline: line annotation grounded in reference editions — [arXiv 2608.25140](https://arxiv.org/html/2608.25140)

**Muharaf (NeurIPS 2024 D&B)**
- 1,644 images, 36,311 text lines and 4,867 text regions, written roughly from the early 19th to the early 21st century (Levantine/Lebanese archival manuscripts, letters and documents) — [arXiv 2406.09630](https://arxiv.org/html/2406.09630v2)
- Public part: 1,216 images, CC BY-NC-SA 4.0, on Zenodo record 11492215. Restricted part: 428 images under a proprietary research-only license with no redistribution, available on request from the Phoenix Center for Lebanese Studies (USEK). The ScribeArabic tool saves annotations as JSON, and a separate `xml_converter` repo converts them to PAGE XML. A line-image version is on HF as "muharaf-public" — [GitHub MehreenMehreen/muharaf](https://github.com/MehreenMehreen/muharaf)
- The CHURRO catalogue lists the license as "CC BY-NC-SA 2.0". This conflicts with the GitHub README (4.0), and the README is the more authoritative source — [CHURRO arXiv 2509.19768](https://arxiv.org/pdf/2509.19768)
- HF page-level mirrors include `Omarkhaledok/muharaf-public-pages` and `TheRealOKAI/muharaf-public-pages` — [HF](https://huggingface.co/datasets/Omarkhaledok/muharaf-public-pages)

**RASAM 1 + RASAM 2 (Maghribi, BULAC)**
- 450 images in total, 11,290 lines and 1,006,096 characters. RASAM 1 has 300 images. RASAM 2 has 250 images from 15 manuscripts with 3,750 lines and includes Berber written in Arabic script. Format is PAGE XML with regions, baselines and text. **License Apache 2.0**, which permits commercial use. Images come through the BULAC IIIF server. The official line-level version is at `huggingface.co/datasets/calfa-ai`. The README does not say clearly whether the RASAM 2 data sits in the same repo — [GitHub calfa-co/rasam-dataset](https://github.com/calfa-co/rasam-dataset)
- RASAM 2 is described as a benchmark for HTR and layout analysis (CHR 2024) — [École des chartes](https://chartes.psl.eu/recherche/centre-jean-mabillon/publications-des-chercheurs/enhancing-arabic-maghribi-handwritten-text-recognition-rasam-2-comprehensive-dataset-and)
- A related Maghribi set, TariMa, has 2,673 lines under CC BY 4.0 and is listed on HTR-United — [htr-ottoman DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md); repo [calfa-co/tarima](https://github.com/calfa-co/tarima)

**NAKBA NLP 2026 shared task (Omar Al-Saleh memoirs)**
- 16 documents written between 1951 and 1965, about 6,395 pages and about 1.6M words (Palestine Memory Project). Line-level, expert-verified transcriptions. The CFP gives about 15,962 train and about 1,774 dev line images. The best HTR system (Misraj AI) reached CER 0.079 and WER 0.244. Contributed transcriptions and system outputs are released under CC-BY-4.0, and the overview says the dataset and evaluation scripts are public — [ACL Anthology 2026.nakbanlp](https://aclanthology.org/2026.nakbanlp-1.0.pdf); [CFP](https://groups.google.com/g/sigarab/c/vsLnWMCg5VI)
- HF `U4RASD/omar-al-saleh-manuscripts-segments` lists about 15,969 train, 2,095 test and 2,671 blind-test lines. This is 20th-century modern handwriting, not classical manuscript — [HF](https://huggingface.co/datasets/U4RASD/omar-al-saleh-manuscripts-segments)

**Combined collection on HF**
- `TheSeniorTeam/Arabic_Manuscript_Collection_Dataset` merges five Arabic HTR datasets (including AraMS-28k and KHATT) into one format with 82,561 labelled images in total. It is CC BY-NC-SA 4.0 — [HF](https://huggingface.co/datasets/TheSeniorTeam/Arabic_Manuscript_Collection_Dataset)

**Layout and line segmentation**
- BADAM: 400 Arabic and Persian manuscript pages from four digital collections, annotated with baselines (PAGE XML plus bitmasks). Zenodo DOI 10.5281/zenodo.3274428, 4.6 GB, v1.0 (2019). It is described as "freely licensed" but the exact CC variant is UNVERIFIED. The usual split is 320 train / 80 test — [arXiv 1907.04041](https://arxiv.org/abs/1907.04041); [Zenodo](https://zenodo.org/records/3274428)
- OpenITI `arabic_ms_data`: 10 ALTO pages with baselines only and no transcription — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)
- OttomanPages (Osmanlica.com): Ottoman page-zone segmentation with no text, Zenodo 22756788. License not stated — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)

**Older and auxiliary datasets**
- VML-HD: 680 pages from 5 books dated 1088–1451, 121,636 sub-word annotations (bounding boxes plus character sequence). Released "for the purpose of research"; no specific license named. It has no line transcriptions and suits word spotting and recognition — [ResearchGate/ICDAR 2017](https://www.researchgate.net/publication/320664779_VML-HD_The_historical_Arabic_documents_dataset_for_recognition_systems)
- KHATT: modern Arabic handwriting at line level (KFUPM, khatt.ideas2serve.net) — [NIST BDBC](https://tsapps.nist.gov/BDBC/Search/Details/565). HF mirrors: `benhachem/KHATT`, `johnlockejrr/KHATT_v1.0_dataset` — [HF](https://huggingface.co/datasets/johnlockejrr/KHATT_v1.0_dataset)
- HTR-United catalogue: a visualisation shows only 3 Arabic-script datasets in the catalogue (Latin 90). A list dated 2026-09 counts 138 datasets, and the Arabic-script entries are RASAM, TariMa, TranscriboQuest (153 lines) and IRHAS (10,825 lines, Aljamiado, made with eScriptorium) — [HTR-United visualization](https://htr-united.github.io/visualization); [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)
- A 2026 preprint found errors in Arabic-script HTR datasets that affect both training and evaluation, so data quality needs checking — [arXiv 2606.18884](https://arxiv.org/pdf/2606.18884)

### Inferences
- For a classical Naskh/Ruq'ah manuscript model, the strongest open training material is AraMS-28k plus Muharaf-public plus RASAM. Added together, that is roughly 70k+ lines.
- AraMS-28k contains a `gemini_raw` field, which suggests parts of the GT pipeline used an LLM. Use only the `gt_raw` field.
- If the plan is local, archival and possibly commercial, only RASAM (Apache 2.0), TariMa (CC BY 4.0) and the NAKBA outputs (CC-BY-4.0) are freely usable. Models trained on NC data are subject to the same NC condition in practice. Whether model weights count as a derivative work is legally contested.

### Gaps
- HADARA80P: no source found, so its current availability and license are unknown.
- IFN/ENIT and KHATT: their exact license terms (research only, registration required?) were not confirmed in any source.
- The exact license of BADAM could not be confirmed because Zenodo was unreachable.
- Two KITAB/OpenITI items could not be confirmed: separate public Arabic manuscript line GT outside MAKHZAN, and a Kraken 7.1 multilingual base model (August 2026). One page claimed the base model exists, but the claim could not be confirmed.

## 2. Persian (nasta'liq / shekasteh) datasets

### Takeaway
HPMD (2026) is the only historical Persian manuscript line dataset found, and it focuses on shekasteh and nasta'liq. The other Persian sets (PHTD, MPHD, DastKhat) are modern handwriting. Licenses mostly could not be verified.

### Cited Findings
- HPMD: 223 pages, 3,678 lines and 37,631 words, annotated by 11 people with region, line and text levels. By script: shekasteh 173 pages, nasta'liq 48, naskh 2. Split 2,329 / 614 / 735 lines. PAGE XML (Transkribus export) with JPG images. The baseline is a CRNN+CTC fine-tuned from the `all_arabic` model. There are no word-level boxes — [arXiv 2609.34490](https://arxiv.org/html/2609.34490v1)
- PHTD: 140 pages, 47 writers, 1,787 lines and 27,073 words. Page images with pixel masks and no official line splits. Modern handwriting — [search summary / survey arXiv 2203.08504](https://arxiv.org/pdf/2203.08504)
- MPHD: 500 writers, line-level, 58 characters; built for HTR, line segmentation and writer ID — [GitHub jampour/MPHD-Persian-Handwriting-Dataset](https://github.com/jampour/MPHD-Persian-Handwriting-Dataset)
- DastKhat: sentence-level modern Persian handwriting, on HF — [GitHub AmirRezaFarahmand/DastKhat](https://github.com/AmirRezaFarahmand/DastKhat)
- BADAM also contains Persian manuscript pages (baselines only) — [arXiv 1907.04041](https://arxiv.org/abs/1907.04041)
- MAKHZAN contains Persian manuscript and print data (see section 3).
- Joint training across Arabic, Persian and Urdu (KHATT, PHTD, NUST-UHWR) improves results in low-data settings of 100–1,000 lines, with the gain strongest for CRNNs — [arXiv 2605.02089](https://arxiv.org/html/2605.02089); [arXiv 2605.05900](https://arxiv.org/abs/2605.05900)

### Inferences
- Shekasteh or ta'liq-style Ottoman hands could gain from HPMD through transfer learning.

### Gaps
- The licenses of HPMD, MPHD and DastKhat could not be confirmed.

## 3. Ottoman Turkish ground truth

### Takeaway
Open, line-level Ottoman manuscript GT is very scarce. The main source is the Ottoman part of OpenITI MAKHZAN: about 3.8k lines from 30 manuscripts, CC BY-NC-SA 4.0, ALTO with baselines and polygons. The only Kraken model trained on it is still weak, with a CER of about 26%. Most of the other "Ottoman" sets are Latin transliteration or printed material.

### Cited Findings
- OpenITI MAKHZAN as a whole covers Arabic, Persian, Ottoman Turkish and Urdu. It has 208 documents (200 manuscripts plus 8 printed Urdu works), CC BY-NC-SA 4.0. Zenodo v2025.1.1 (`OpenITI-Makhzan_Data_2025-1-1.zip`, 4.1 GB) shows that a newer version exists — [Zenodo 16410106](https://zenodo.org/records/16410106); paper JOHD (DOI 10.5334/johd.465, May 2026) — [JOHD](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.465)
- One roundup describes MAKHZAN as having "nearly 1,500 page images" — [islamiclaw.blog roundup](https://islamiclaw.blog/2026/06/05/weekend-scholarship-roundup-331/data-science)
- MAKHZAN Ottoman part: 30 manuscripts, 248 pages and 3,868 lines (3,762 transcribed). Scripts are naskh, divani, ta'liq, nasta'liq, riq'a and mixed. Human GT in ALTO v4 with baselines and polygons. Newer DOI 10.5281/zenodo.19861912 — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)
- The `htr-ottoman` Kraken model was fine-tuned on 2,757 MAKHZAN naskh lines, starting from the OpenITI Ottoman print model (CC0). Test CER on 17 unseen manuscripts went from 37.0% to 26.3%; for naskh, 35.2% to 23.7%. The model `ota_naskh_makhzan_v0.1.0` is CC BY-NC-SA 4.0 (Zenodo 10.5281/zenodo.23502722) — [GitHub YusufByn/htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- Akis (Sabancı / Vienna / Medeniyet, DAS 2024): printed Ottoman text with Latin transcription. The project describes about 700 pages and 14,000 lines, but only the test split is public. Printed test CER is 6.59% — [Sabancı research](https://research.sabanciuniv.edu/id/eprint/50453/); [GitHub issue](https://github.com/verimsu/Akis-Ottoman-Dataset/issues/1). The public release holds 8,036 lines from 13 printed books under Apache 2.0, with Latin transliteration only — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)
- Osmanlica.com rik'a test set: 85 pages and 1,575 lines in Arabic script plus transliteration, "for research and academic" use. Osmanlica.com said it may be used academically with citation — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md); [osmanlica.com/test](https://osmanlica.com/test)
- CHURRO Ottoman subset (Osman Ağa memoirs, 243 pages, paragraph-level alignment): license is contradictory (research only / CC BY-SA 4.0 / CC BY 4.0) — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md); [HF stanford-oval/churro-dataset](https://huggingface.co/datasets/stanford-oval/churro-dataset)
- RikaOCR (Ottoman State Archives data): the data license is "pending decision" and the BOA images are not distributed. OtaHTR-search (Bâkî's Dîvân) is CC0, but its text is automatic output, not GT — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)
- Transkribus "Ottoman Fatwa Manuscripts" model (htrId 169801): CER 5.94% is reported, but the GT is not public — [GitHub Kutlu24/ottoman-rag](https://github.com/Kutlu24/ottoman-rag)
- The Ottoman Text Recognition Network (Vienna) has no public dataset; access is on request — [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)
- An SSRN paper reports multilingual Arabic, Persian and Ottoman TrOCR HTR work (Broadwell, Patel, Tekgürler) — [SSRN 5190984](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5190984)

### Inferences
- Rik'a and divani have essentially no open GT, so an Ottoman archive project will have to produce its own GT. In practice that means a few thousand lines, made in eScriptorium.
- MAKHZAN plus AraMS-28k (which contains Ruq'ah) plus HPMD (ta'liq/shekasteh) look like a reasonable pretraining mix for Ottoman hands. This is an inference and has not been tested.

### Gaps
- The DATASETS.md file is one researcher's inventory (dated 2026-09/10). It is detailed but not peer reviewed.
- The number of pages and lines in the newest MAKHZAN release could not be confirmed.

## 4. Synthetic data generation

### Takeaway
For Arabic script, font-based synthetic line rendering is known to help pretraining. Diffusion-based handwriting generation works only at word level so far and is not a mature tool for manuscript lines.

### Cited Findings
- HATFormer (historical Arabic HTR) reports that starting from English OCR weights is not enough and that synthetic Arabic pretraining is required. It also releases a synthetic image generation pipeline — [ResearchGate HATFormer](https://www.researchgate.net/publication/384630312_HATFormer_Historic_Handwritten_Arabic_Text_Recognition_with_Transformers)
- Arabic-One-DM: a diffusion model for Arabic word images, pretrained on synthetic words rendered in calligraphic fonts — [GitHub 7abushahla/Arabic-One-DM](https://github.com/7abushahla/Arabic-One-DM)
- The GCDA-UDL synthetic HTR line generator lists Arabic, Persian and Urdu as "unsupported" — [GitHub GCDA-UDL](https://github.com/GCDA-UDL/software-synthetic-htr-generator)
- In the "Quo Vadis HTG for HTR" study (ICCVW 2025), pretraining on synthetic lines from VATr++, DiffusionPen and Emuru followed by fine-tuning on little real data helped for historical, low-resource collections. Arabic was not tested — [arXiv 2508.09936](https://arxiv.org/pdf/2508.09936)

### Gaps
- No open generator built specifically for synthetic Arabic manuscript lines (with page textures and margin notes) was found.

## 5. License summary

### Takeaway
Commercial or unrestricted use: RASAM (Apache 2.0), TariMa (CC BY 4.0), NAKBA outputs (CC-BY-4.0), Akis public part (Apache 2.0, printed). Non-commercial: AraMS-28k, Muharaf-public, MAKHZAN, the htr-ottoman model (all CC BY-NC-SA 4.0). Research only: Muharaf restricted part, VML-HD, Osmanlica rik'a test set.

### Cited Findings
- See the sources above: [rasam](https://github.com/calfa-co/rasam-dataset), [AraMS-28k](https://github.com/ArchaText/AraMS-28k-Dataset), [Muharaf](https://github.com/MehreenMehreen/muharaf), [MAKHZAN](https://zenodo.org/records/16410106), [NAKBA](https://aclanthology.org/2026.nakbanlp-1.0.pdf), [DATASETS.md](https://github.com/YusufByn/htr-ottoman/blob/main/DATASETS.md)

### Inferences
- If a public institution builds an in-house reading tool for non-commercial archival use, NC licenses are generally usable, but attribution and the SA (share-alike) condition must be followed.

### Gaps
- Licenses for BADAM, HPMD, KHATT and IFN/ENIT not verified.
