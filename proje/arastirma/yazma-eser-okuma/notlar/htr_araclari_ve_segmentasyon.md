# Open-source HTR/OCR engines and segmentation tools for local reading of Arabic-script manuscripts (status Dec 2026)

Research notes. Network limits in this session: kraken.re, arxiv.org and huggingface.co could not be fetched directly (DNS blocked), and the GitHub API was blocked. Facts come from PyPI JSON metadata (fetched live 2026-12-17), the GitHub HTML page for kraken, and WebSearch snippets of primary sources (kraken changelog, arXiv abstracts). Items quoted only from search snippets are marked "(snippet)".

## 1. Kraken and eScriptorium: current state, Arabic/RTL, segmentation, training, Apple Silicon, model repository

### Takeaway
Kraken is the most mature, actively maintained, fully local open-source HTR engine built for RTL/Arabic script. The latest release is 7.3 (2026-12-04), under Apache-2.0. It runs on macOS ARM. Since 7.0 it picks the "highest-performance available device" automatically. Release 7.1 added pretrained multilingual PP-OCRv6-based base models (tiny/small/medium) with published Arabic and Persian CER, which makes fine-tuning on a small archive dataset realistic. eScriptorium is the matching web GUI for annotation and training; it self-hosts via Docker.

### Cited Findings
- Latest kraken on PyPI is **7.3, uploaded 2026-12-04**; requires Python >=3.10,<3.15; homepage kraken.re — [PyPI kraken JSON](https://pypi.org/pypi/kraken/json)
- License **Apache-2.0**, about 1.1k GitHub stars and 179 forks. Runs on "Linux or Mac OS X (both x64 and ARM)". Features "Right-to-Left, BiDi, and Top-to-Bottom script support", "Fully trainable layout analysis, reading order, and character recognition", "Variable recognition network architecture", and a "Public repository of model files" on Zenodo (zenodo.org/communities/ocr_models). Install with `pipx install kraken` / `pip install kraken` / `pip install kraken[pdf]`; get the default model with `kraken get 10.5281/zenodo.10592716`; uses the baseline segmenter via `segment -bl` — [GitHub mittagessen/kraken](https://github.com/mittagessen/kraken)
- Kraken **7.0 stable released 2026-04-07**. Breaking change: "recognition and segmentation inference accelerators now default to auto, selecting the highest-performance available device". 7.0.1 released 2026-04-24 (snippet) — [kraken changelog](https://kraken.re/main/changelog.html)
- Kraken **7.1** "adds a recognition architecture based on PP-OCRv6 with pretrained multilingual base models in tiny, small, and medium sizes", with hyperparameters "optimized for historical material" (snippet) — [kraken changelog](https://kraken.re/main/changelog.html); [newreleases: kraken 7.1](https://newreleases.io/project/github/mittagessen/kraken/release/7.1)
- 7.1 published test CER (tiny / small / medium): **Arabic (1,926 lines): 20.11 / 13.63 / 9.38 %** (WER 68.77 / 52.44 / 38.90). **Persian (990 lines): 9.34 / 5.98 / 4.66 %** (snippet) — [kraken changelog](https://kraken.re/main/changelog.html)
- **Ottoman Turkish CER in the 7.1 notes: tiny 10.70 %, small 7.22 %, medium 5.92 %**. The snippet did not say whether this test set is print or handwriting (snippet) — [kraken changelog](https://kraken.re/main/changelog.html)
- The developers caution that "outside of Western European languages, Hebrew, and to a lesser extent Arabic, the used datasets are usually not designed for generalized model training" (snippet) — [kraken changelog](https://kraken.re/main/changelog.html)
- Base models are published on Hugging Face, for example `small-models-for-glam/kraken-ppocrv6-medium` (page not fetchable here) — [HF kraken-ppocrv6-medium](https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium)
- An independent paper ("A Free Lunch? Adapting PP-OCRv6 for Historical Text Recognition") reports that PP-OCRv6 small and medium beat the earlier kraken baseline in macro CER/WER, both zero-shot and after fine-tuning, on MAKHZAN. Tiny does not (snippet) — [arXiv 2609.20064](https://arxiv.org/pdf/2609.20064)
- Model repository: **htrmopo** (kraken's model-repository library) is at 0.6, released 2026-07-22 — [PyPI htrmopo JSON](https://pypi.org/pypi/htrmopo/json); model repository docs — [kraken docs: Model Repository](https://kraken.re/6.0.0/advanced/repo.html)
- Apple Silicon GPU (MPS): no kraken release note explicitly mentioning MPS was found. A third-party project (nyshporka) reports kraken-based segmentation on MPS running 7–14x faster than CPU with identical text output, gated on a specific torch version — [GitHub PR nyshporka #31](https://github.com/SERGIUSH-UA/nyshporka/pull/31)
- eScriptorium self-hosting: guides call for a Linux host (Ubuntu 20.04+/Debian 11+), Docker Engine 20.10+, Compose v2, at least 4 GB RAM, about 20 GB disk, and port 8000. Optional GPU via the NVIDIA Container Toolkit. A third-party image pins eScriptorium 26.04.1, Python 3.12, PyTorch 2.7.1, and has a CPU-only build. Redis is "not optional", and the non-Docker install needs libvips plus a JVM for PySpark/Passim — [Xicobot docker guide](https://github.com/Xicobot/escriptorium-instalation-docker); [eScriptorium wiki: Install without Docker](https://gitlab.com/scripta/escriptorium/-/wikis/full-install); [UB-Mannheim eScriptorium fork](https://github.com/UB-Mannheim/escriptorium)
- OpenITI adopted kraken/eScriptorium for Arabic-script work; kraken was designed with RTL and connected scripts in mind — [Reliable AI session notes (UNM)](http://amaranth.unm.edu/reliable-ai//sessions/transcribing-handwritten-documents/); [Advances and Limitations in Open Source Arabic-Script OCR (arXiv 2402.10943)](https://arxiv.org/pdf/2402.10943)
- Community Ottoman manuscript model: YusufByn/htr-ottoman fine-tunes an OpenITI Ottoman print model on handwritten naskh from OpenITI MAKHZAN. CER on 17 unseen manuscripts drops from 37.0 % to 26.3 %. Model on Zenodo, DOI 10.5281/zenodo.23502722. Personal project, preliminary — [GitHub YusufByn/htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- Princeton CDH's htr2hpc project tracks kraken versions via dependabot, which shows eScriptorium/kraken being integrated into HPC workflows — [htr2hpc PR #243](https://github.com/Princeton-CDH/htr2hpc/pull/243)

### Inferences
- On an M2 MacBook Air, `pip install kraken` should work natively. CPU inference of the tiny/small models should be practical. MPS acceleration is plausible via the "auto" device but not officially documented; plan for CPU and treat MPS as a bonus.
- eScriptorium's Docker stack targets Linux. On macOS it would run through Docker Desktop (ARM images may need to be built locally) without GPU passthrough to MPS. A lighter path for a Mac is to annotate in eScriptorium (on a Linux box or VM) and train or infer with the kraken CLI natively on the Mac.
- Published Arabic CER (9–20 %) for generic base models means archive-specific fine-tuning (a few hundred to a few thousand lines) is needed for usable output on a specific collection or hand.

### Gaps
- Could not read the full 7.1–7.3 changelog (kraken.re blocked), so no exact 7.1/7.2/7.3 release dates, no detail on ONNX/CoreML export, and no confirmation of the Ottoman test-set type.
- Could not confirm the eScriptorium official release cadence or the version on gitlab.com/scripta/escriptorium (GitLab not fetched).
- No official statement found on MPS for kraken training (as opposed to inference).

## 2. Alternatives: license, local install, Mac M2 compatibility, training, maintenance

### Takeaway
For fully local Arabic-script manuscript HTR, kraken is the only engine that combines active maintenance, RTL support, trainable segmentation and ready Arabic/Persian/Ottoman base models. PyLaia and Calamari are trainable but stale. Loghi is inactive and has no Mac support. Surya, PaddleOCR and docTR are active but print-oriented. Tesseract is weak on handwriting. Transkribus is cloud-based, with no confirmed on-premise option.

### Cited Findings
Version and date facts come from PyPI JSON fetched 2026-12-17.
- **PyLaia** 1.1.2, released 2024-10-16, MIT, Python >=3.9,<3.11 (no Python 3.11+). Maintained by Teklia — [PyPI pylaia](https://pypi.org/pypi/pylaia/json); [Teklia open source](https://www.teklia.com/en/open-source)
- **Calamari-OCR** 2.3.1, released 2024-11-12, GPL-3.0 — [PyPI calamari-ocr](https://pypi.org/pypi/calamari-ocr/json)
- **docTR** (Mindee) 1.2.0, released 2026-11-24, Python >=3.11 — [PyPI python-doctr](https://pypi.org/pypi/python-doctr/json)
- **PaddleOCR** 3.8.0, released 2026-12-03, Apache-2.0 — [PyPI paddleocr](https://pypi.org/pypi/paddleocr/json)
- **Surya** 0.24.1, released 2026-12-04, PyPI license field "Apache-2.0" (model weights have separate terms; not verified here) — [PyPI surya-ocr](https://pypi.org/pypi/surya-ocr/json)
- **YALTAi** 2.0.5, released 2025-01-21, MIT. It "injects YOLOv5 in the segmentation pipeline of Kraken 4.1", i.e. object-detection-based region segmentation — [PyPI YALTAi](https://pypi.org/pypi/yaltai/json); [BADAM/YALTAi search context](https://www.alphaxiv.org/@benjamin-kiessling)
- **OCR-D core** 3.13.3, released 2026-09-16, Apache-2.0 — [PyPI ocrd](https://pypi.org/pypi/ocrd/json)
- **Loghi** (KNAW HuC): open source, with three parts: Laypa (layout/baseline), Loghi HTR, Loghi Tooling. Its tool page lists loghi-htr 2.3.2 as **"Inactive"** (stable, no longer developed). It is described as best on Linux, with "Macs not currently supported", and needs an NVIDIA GPU. A university study found nonadapted Loghi at 22 % CER vs Transkribus 6 % after training, on Dutch text (snippet) — [KNAW loghi-htr 2.3.2](https://tools.huc.knaw.nl/loghi-htr/2.3.2/)
- **Transkribus**: hosted/cloud platform. Search found no on-premise option. It claims Arabic, Hebrew and Ottoman support. Public models include "OttomanTurkish_generic" (mixed handwriting and print; handwritten data from a Mecmua poetry collection, the poet Keşfī and QHoD correspondence; 11.6 % validation CER) and "OttomanTurkish_Print_v2" (7.6 % validation CER, print only) — [Transkribus OttomanTurkish_generic](https://www.transkribus.org/models/ottoman-turkish-generic); [OttomanTurkish_Print_v2](https://www.transkribus.org/models/ottomanturkish-print-v2); [Transkribus handwriting](https://www.transkribus.org/handwriting-ocr)
- Older Transkribus Ottoman print work (Kirmizialtin & Wrisley, DHQ 2022): 7.21 % validation CER, with a documented RTL/LTR directionality problem — [DHQ 16(2) PDF](https://archive.nyu.edu/bitstream/2451/63909/2/Kirmizialtin_Wrisley_AutomatedTranscription.pdf)
- **Arkindex (Teklia)** is a platform that integrates Tesseract, PyLaia, Kraken, DAN and Google Vision. It is a commercial platform; Teklia publishes PyLaia and other libraries as open source — [Teklia Arkindex](https://www.teklia.com/en/arkindex); [Teklia open source](https://www.teklia.com/en/open-source)
- **Surya vs Tesseract** on mixed Arabic/English/French documents: among self-hosted systems, Surya had the lowest mean CER (0.199) vs Tesseract (0.333). Tesseract was weakest on handwriting, low-resolution forms and dense bilingual layouts. A cloud system (Datalab) led on manuscripts and calligraphy (snippet) — [arXiv 2610.25235](https://arxiv.org/html/2610.25235)
- **VLMs vs Tesseract** on 8 Arabic datasets ("When Do VLMs Help Arabic Manuscript OCR?", Farazi et al., preprint): median CER Qwen 55.8 % vs Tesseract 77.4 %. QARI-OCR reaches 167.2 % normalised CER on Muharaf and showed the "strongest hallucination pattern". Tesseract→Qwen correction cuts Muharaf CER from 69.2 % to 60.6 %. Correction fails on Maghribi script (snippet) — [arXiv 2608.22366](https://arxiv.org/abs/2608.22366)
- Fine-tuned TrOCR on Arabic handwriting reported at about 4.1 % CER, but the paper is weak evidence (unclear benchmark) — [ResearchGate TrOCR Arabic](https://www.researchgate.net/publication/404392289_An_Intelligent_OCR_Approach_for_Arabic_Handwriting_Using_a_Fine-Tuned_TrOCR_Model)

### Inferences
- Mac M2 compatibility, inferred from packaging (pure-Python/PyTorch). Not verified by running anything:
  - Likely OK natively: kraken, docTR, Surya, Tesseract (Homebrew).
  - PaddleOCR needs PaddlePaddle CPU wheels for macOS ARM (exist historically; not re-verified).
  - PyLaia is capped at Python <3.11, so it needs an older Python env.
  - Loghi: explicitly unsupported on Mac.
- Off-the-shelf Tesseract, Surya, PaddleOCR and docTR are print OCR. None ships Arabic manuscript-handwriting models, so they are not substitutes for a trained HTR model on yazma eserler.
- General VLMs (Qwen, QARI) are unreliable on manuscripts: high CER and hallucinations. That matches the risk profile the user wants to avoid.

### Gaps
- PERO-OCR: PyPI metadata parse failed and no search results came back, so its maintenance, license and Arabic support are unverified.
- GitHub star counts and last-commit dates could not be retrieved (GitHub API blocked) except for kraken.
- Tesseract version and Arabic traineddata details (ara, fas, script/Arabic; whether any Ottoman "ota" model exists) were not verified in this session.
- No confirmed on-premise or offline Transkribus option was found. Absence is not proof.
- Calamari's and PyLaia's Arabic manuscript usage was not found. No published PyLaia Arabic/Persian/Ottoman model was located.

## 3. Line and region segmentation for manuscripts (curved lines, marginalia/hawashi, diagonal text)

### Takeaway
Kraken's trainable baseline segmenter (blla, `segment -bl`) is the standard open tool for Arabic-script manuscripts. It was trained and evaluated on BADAM, a 400-page Arabic/Persian baseline dataset whose annotation splits baselines at marginalia/main-body boundaries. Marginal glosses and nested commentary remain hard for all current layout models, so archive-specific segmentation fine-tuning is expected. YALTAi adds YOLO-based region detection but targets kraken 4.1 and was last released in January 2025.

### Cited Findings
- **BADAM** (Kiessling, Stökl Ben Ezra, Miller, 2019): freely licensed baseline-detection dataset of **400 annotated page images from four digital collections of Arabic and Persian manuscripts** (some secondary sources say "42 manuscripts", probably a count of source manuscripts, unconfirmed). Split 320 train / 80 test, about 107,700 lines, in PAGE XML and bitmask formats. Zenodo DOI 10.5281/zenodo.3274428 — [arXiv 1907.04041](https://arxiv.org/pdf/1907.04041); [OpenAIRE/Zenodo record](https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.3274428)
- BADAM annotation rules: a baseline is split in multi-column text and at **marginalia/main-body boundaries**; poem hemistichs are annotated as one baseline per verse. Kraken's baseline detection was trained and tested on BADAM. A cited F-measure is 93.7 % on BADAM (model unclear) (snippet) — [BADAM, ResearchGate](https://www.researchgate.net/publication/334360608_BADAM_A_Public_Dataset_for_Baseline_Detection_in_Arabic-script_Manuscripts)
- A recent paper states that "marginal glosses, nested commentary, rubrication, colophons, and paratextual zones remain difficult" for layout models (snippet) — [ACM: Towards Accurate Recognition of Historical Arabic Manuscripts](https://dl.acm.org/doi/10.1145/3744243)
- **AraMS-28k** (2026 preprint): presented as the largest public line-level dataset of historical Arabic manuscripts, with **margin and insertion-anchor annotations**. Its kraken baseline per-book CER is 11.65 % Ruq'ah, 22.62 % Naskh, 32.71 % Maghrebi (snippet) — [arXiv 2608.26921](https://arxiv.org/pdf/2608.26921)
- **RASAM** (OpenITI/BULAC, Maghrebi manuscripts, ICDAR 2021, CHR 2024): the GitHub page cites 450 images and 11,290 lines; AraMS-28k describes about 300 pages and 7,540 lines (conflicting) — [GitHub OpenITI/rasam-dataset](https://github.com/OpenITI/rasam-dataset); [arXiv 2211.16147 Maghribi results](https://arxiv.org/pdf/2211.16147)
- **OpenITI MAKHZAN**: open annotated dataset of Arabic, Persian, Ottoman Turkish and Urdu print and manuscript data (Zenodo). The data paper covers 208 documents (200 manuscripts plus 8 printed Urdu works), about 1,500 page images, produced 2019–2025 — [Zenodo OpenITI MAKHZAN](https://zenodo.org/records/19861912); [JOHD data paper (Miller)](https://reference-global.com/download/article/10.5334/johd.465.pdf)
- **HTR-United** catalog lists Arabic-script datasets, including Maghrebi handwriting and Spanish Aljamiado — [HTR-United catalog](https://htr-united.github.io/catalog.html)
- A label-error-detection framework for Arabic-script HTR datasets exists (2026) — [arXiv 2601.16713](https://arxiv.org/pdf/2601.16713)
- An HF collection merges five Arabic HTR datasets into one format (82,561 labelled images) — [HF Arabic_Manuscript_Collection_Dataset](https://huggingface.co/datasets/TheSeniorTeam/Arabic_Manuscript_Collection_Dataset)

### Inferences
- For Ottoman/Arabic yazma pages with derkenar (marginal notes) and diagonal hawashi, plan to: (a) start from kraken's default blla model; (b) fine-tune segmentation on about 50–200 archive pages annotated in eScriptorium, with region types such as main text and margin; (c) use AraMS-28k margin annotations and BADAM as additional training data.
- Strongly diagonal or rotated marginalia probably need region-level rotation handling or explicit training examples. No tool was found that handles it out of the box.

### Gaps
- Could not verify YALTAi compatibility with kraken 7.x. It targets kraken 4.1 and its last release was Jan 2025, so it is likely stale.
- No Arabic-specific pretrained segmentation model file (e.g. a published BADAM-trained blla model on Zenodo or HF) was confirmed by URL in this session.
- No public benchmark of segmentation accuracy specifically on diagonal or curved marginalia was found.

## 4. Published CER benchmarks for Arabic-script manuscripts

### Takeaway
Reported numbers are scattered across incompatible protocols. Trained compact CTC models (kraken, Phoenix) reach roughly 5–10 % CER in-domain. Generic or untrained models and VLMs range from 20 % to over 100 %. Fine-tuning on the target collection is the decisive factor.

### Cited Findings
- **Phoenix/Athar** (2026 preprint): a compact CNN–BiLSTM–CTC recognizer with **7.424 % CER on the RASAM test split** (beam decoding). The authors stress that low average CER is "necessary but not sufficient" for scholarly use (snippet) — [arXiv 2608.19385](https://arxiv.org/html/2608.19385)
- Kraken 7.1 base models: Arabic 9.38–20.11 %, Persian 4.66–9.34 %, Ottoman 5.92–10.70 % CER (medium to tiny; test-set nature unclear) — [kraken changelog](https://kraken.re/main/changelog.html)
- AraMS-28k kraken baseline: 11.65 % (Ruq'ah) / 22.62 % (Naskh) / 32.71 % (Maghrebi) per-book CER — [arXiv 2608.26921](https://arxiv.org/pdf/2608.26921)
- Community Ottoman naskh kraken model: 37.0 % → 26.3 % CER on unseen manuscripts — [GitHub YusufByn/htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- Transkribus OttomanTurkish_generic: 11.6 % validation CER (mixed handwriting and print). A secondary source reports an "Ottoman Fatwa Manuscripts" Transkribus model at 5.94 % CER (unverified) — [Transkribus model page](https://www.transkribus.org/models/ottoman-turkish-generic); [GitHub Kutlu24/ottoman-rag](https://github.com/Kutlu24/ottoman-rag)
- VLMs and Tesseract on 8 Arabic datasets: median CER Qwen 55.8 %, Tesseract 77.4 %; QARI 167.2 % normalised CER on Muharaf — [arXiv 2608.22366](https://arxiv.org/abs/2608.22366)
- Other 2026 datasets and tasks: ATHAAR (medieval scientific Arabic manuscripts HTR dataset) — [arXiv 2611.08091](https://arxiv.org/pdf/2611.08091); NAKBA NLP 2026 shared task with an HTR track on Arabic handwritten manuscripts — [ACL Anthology 2026.nakbanlp-1.7](https://aclanthology.org/2026.nakbanlp-1.7.pdf); Latin vs Arabic HTR performance-gap analysis — [arXiv 2606.18884](https://arxiv.org/pdf/2606.18884)

### Inferences
- Realistic expectation for an Ottoman/Arabic yazma archive on a local kraken pipeline: about 20–35 % CER zero-shot. Fine-tuning on a few thousand transcribed lines per hand or script type could plausibly bring this to about 5–10 %. This extrapolates from the figures above and is not a measured result.

### Gaps
- No unified benchmark compares kraken, PyLaia, TrOCR, Surya and VLMs on the same Arabic manuscript test set.
- Could not open the arXiv full texts to verify table values and metric definitions (arxiv.org blocked). All arXiv numbers above are from search snippets.
