# Comparable Arabic-script manuscript reading projects and local deployment on an M2 MacBook Air (as of Dec 2026)

> Method note: WebFetch could not reach arxiv.org, ceur-ws.org or openhumanitiesdata.metajnl.com from this environment (host not allowed). Everything below comes from WebSearch result summaries and abstracts. Figures marked "(summary-level)" should be checked against the full paper before they are quoted in a final report. Several cited arXiv IDs are from 2026 (26xx.xxxxx). They are recent preprints, not peer-reviewed.

## 1. Comparable projects: what was built, the accuracy reached, and how much ground truth it took

### Takeaway
Every successful open project uses the same recipe: Kraken/eScriptorium (or Transkribus), a base model, and in-domain fine-tuning on a few hundred to a few thousand transcribed lines. Out-of-the-box CER on an unseen manuscript hand is usually 20–40%. Fine-tuning on a small set from the same hand or collection brings it to about 5–15%. Below about 5% is reported mainly for single, homogeneous hands. Zero-shot VLMs (Gemini, Qwen, CHURRO, Qari) are still clearly behind supervised HTR on Arabic manuscripts.

### Cited Findings
**OpenITI / AOCP / MAKHZAN (Kraken + eScriptorium ecosystem)**
- Kraken was developed with right-to-left scripts like Arabic in mind. OpenITI's Arabic-script OCR work centres on eScriptorium, and the MAKHZAN dataset integrates directly with Kraken and eScriptorium — [OpenITI MAKHZAN, JOHD](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.465)
- MAKHZAN contents: ground truth for 208 documents (200 manuscripts, 8 printed Urdu), about 1,500 page images in Arabic, Persian, Ottoman Turkish and Urdu, exported as ALTO XML. 1,227 of 1,497 pages are fully transcribed — [OpenITI MAKHZAN, JOHD](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.465) (summary-level)
- Early OpenITI/Kiessling OCR work on printed Arabic reached over 97.5% accuracy with 800–1,000 lines of training data for a single typeface. A general model was less accurate than a typeface-specific one — [Important New Developments in Arabographic OCR (arXiv 1703.09550)](https://www.researchgate.net/publication/315682438_Important_New_Developments_in_Arabographic_Optical_Character_Recognition_OCR); [Advances and Limitations in Open Source Arabic-Script OCR (arXiv 2402.10943)](https://arxiv.org/pdf/2402.10943)
- Kraken training docs: a printed script with a small character set (Arabic, Hebrew) needs about 800 lines. Manuscripts and complex scripts need more — [Kraken training tutorial](https://kraken.re/6.0.0/tutorials/training.html)
- A community project fine-tuned Kraken on MAKHZAN's Ottoman naskh manuscripts (2,757 training lines). On 17 unseen manuscripts, CER went from 37.0% to 26.3% — [YusufByn/htr-ottoman](https://github.com/YusufByn/htr-ottoman); [gusta-bib/ottoman-htr](https://github.com/gusta-bib/ottoman-htr) (small community repos; not independently verified)
- A Persian Nastaliq project reports a baseline CER of 12.09% on a 43-line dev set — [MH-Ghanbari/MAKHZAN-Persian-OCR](https://github.com/MH-Ghanbari/MAKHZAN-Persian-OCR) (tiny test set; low confidence)

**RASAM (Maghribi script; BULAC, Calfa, GIS MOMM, EHESS/PSL)**
- RASAM 1: 300 images from three BULAC manuscripts copied 1734–1875. Final in-domain CER of about 4.8% — [RASAM paper (HAL)](https://halshs.archives-ouvertes.fr/halshs-03430697/); [BnF HTR day slides, N. Lucas](https://www.bnf.fr/sites/default/files/2024-02/BnF%20Journ%C3%A9e%20HTR_Pr%C3%A9sentation%20N.Lucas_.pdf)
- Lucas, Salah and Vidal-Gorène (2022) report that a word-based model specialized for Arabic got below 5% error with only 10 manually transcribed pages. The paper also discusses specialization after fine-tuning on 160 lines — [arXiv 2211.16147](https://arxiv.org/abs/2211.16147) (summary-level)
- In a Maghribi study, the ARA-mWB80 base model went from 21.24% CER to 9.99% after fine-tuning on only 5 pages — [arXiv 2211.16147](https://arxiv.org/pdf/2211.16147) (as quoted in a search summary)
- RASAM 2 (CHR 2024): 3,750 lines from 15 manuscripts. CER fell by nearly 40% on new in-domain and out-of-domain manuscripts. A model starting at 30.46% CER (trained on RASAM 1) dropped to 21.8% after fine-tuning on one manuscript — [Enhancing Arabic Maghribi HTR: RASAM 2 (CEUR Vol-3834)](https://ceur-ws.org/Vol-3834/paper35.pdf); [École des chartes page](https://chartes.psl.eu/recherche/centre-jean-mabillon/publications-des-chercheurs/enhancing-arabic-maghribi-handwritten-text-recognition-rasam-2-comprehensive-dataset-and)
- RASAM data is on Hugging Face — [calfa-ai/RASAM-1](https://huggingface.co/datasets/calfa-ai/RASAM-1). Sources disagree on the license (Apache 2.0, CC BY or MIT) — [HF README](https://huggingface.co/datasets/johnlockejrr/RASAM/blob/main/README.md)
- Calfa maintains an Arabic OCR/HTR benchmark page — [calfa.fr](https://calfa.fr/ocr-arabic-benchmark/)

**Muharaf (NeurIPS 2024 Datasets & Benchmarks)**
- 1,644 page images (1,216 public), 36,311 text lines, early 19th to early 21st century. Letters, diaries, poems, church and legal records, mostly Ruq'ah. Baseline: an adapted Start-Follow-Read model for full pages. Code is at GitHub MehreenMehreen/muharaf — [arXiv 2406.09630](https://arxiv.org/html/2406.09630v2); [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6b8cb6b291045e217c3ff3f854f2fd0f-Abstract-Datasets_and_Benchmarks_Track.html). I did not obtain the exact baseline CER (gap).

**Recent 2026 Arabic manuscript HTR work (preprints)**
- AraMS-28k: described as the largest public line-level dataset of historical Arabic manuscripts, with margin and insertion annotations. Baseline CER rises from 6.48% in-distribution to 25.37% on unseen Naskh and 37.88% on Maghrebi. Kraken per-book CER: 11.65% Ruq'ah, 22.62% Naskh, 32.71% Maghrebi — [AraMS-28k (arXiv 2608.26921)](https://arxiv.org/html/2608.26921) (summary-level)
- "Beyond Recognition" (Phoenix): a compact 4.99M-parameter CNN-BiLSTM-CTC recognizer trained across several Arabic manuscript domains. Character-weighted CER on two large held-out sets fell from 19.98% to 14.93%. Oracle@25 CER was 5.82%, so the correct reading is often among the beam candidates, but automatic reranking recovers less than 4% of that headroom. The authors argue that human review of candidates (the "Athar" workflow) is the practical answer — [arXiv 2608.19385](https://arxiv.org/abs/2608.19385)
- RefLAM: a reference-grounded line-annotation pipeline. Under identical fine-tuning, Kraken beat the transformer HATFormer (Kraken weighted CER 23.31%) — [arXiv 2608.25140](https://arxiv.org/html/2608.25140)
- HATFormer: a transformer (TrOCR-style) line recognizer for historical handwritten Arabic — [arXiv 2410.02179](https://arxiv.org/html/2410.02179v2)
- ATHAAR: medieval scientific Arabic manuscripts (astronomy and mathematics, 11th–19th c.). 3,893 lines, 24 manuscripts, 169 pages, multiple witnesses. Inter-annotator CER is 2.6% (pooled WER 11.7%), so even human transcriptions disagree at about 2–3% CER. VLM HTR models (Gemini, CHURRO, Qari-OCR) performed poorly — [arXiv 2611.08091](https://arxiv.org/abs/2611.08091)
- Wolof Ajami: existing Arabic-script historical-manuscript models gave 61–81% CER on this out-of-domain material — [LREC 2026](https://aclanthology.org/2026.lrec-1.253.pdf)
- A human-in-the-loop label-error detection framework for Arabic-script HTR datasets — [arXiv 2601.16713](https://arxiv.org/pdf/2601.16713)

**VLMs on Arabic manuscripts**
- "When Do VLMs Help Arabic Manuscript OCR?" (2026 preprint): no single approach wins. Zero-shot VLMs are not yet a replacement for supervised HTR. Feeding Tesseract output plus the image into Qwen helps on some sets (Muharaf normalized CER 69.2% to 60.6%, summary-level) but hurts when the OCR prior is script-mismatched (Maghribi). Binarisation and denoising hurt VLMs, and only sharpening helped. Arabic VLM-OCR is also sensitive to diacritics, generation budget and repetition loops — [arXiv 2608.22366](https://arxiv.org/abs/2608.22366); [Pith summary](https://pith.science/paper/2608.22366)
- CHURRO (EMNLP 2025): a 3B open VLM for historical text (46 language clusters, Arabic included). 70.1% normalized Levenshtein similarity on handwritten text, 82.3% on printed. Beats Qwen2.5-VL-3B by 21.3%. Open weights at github.com/stanford-oval/Churro — [ACL Anthology](https://aclanthology.org/2025.emnlp-main.1763/). I found no Arabic-specific figure.

**British Library / Transkribus**
- The British Library ran the RASM2018 competition at ICFHR 2018 (historical Arabic scientific manuscripts) with the University of Salford — [Salford repository](https://salford-repository.worktribe.com/OutputFile/1490263). I found no 2022 BL competition; the brief's "BL Arabic HTR competition" most likely refers to RASM2018/RASM2019.
- The BL's Arabic HTR project used Transkribus — [arXiv 2211.16147](https://arxiv.org/pdf/2211.16147.pdf)
- Transkribus public "Ottoman-Turkish Generic" model (ID 56496): 11.6% CER on its validation set, handwritten plus print, trained for the MultiHTR project. The page describes it as an auxiliary model — [Transkribus model page](https://www.transkribus.org/models/ottoman-turkish-generic)
- Transkribus also has printed Arabic (Dabbas 1706–1711) and Ottoman Turkish print models — [Transkribus blog](https://www.transkribus.org/blog/can-ai-read-arabic-script-transkribus). Transkribus is cloud and credit-based, so it is not a local option.

**Turkey**
- Türkiye Yazma Eserler Kurumu (TÜYEK): over 784,000 manuscripts and rare printed works. A workshop report lists OCR/HTR infrastructure and generative-AI integration as future plans and mentions TÜYEK datasets for a super-resolution pilot. I found no operational TÜYEK HTR pipeline — [TÜYEK workshop report](https://www.yek.gov.tr/rapor/Klasik_Kaynaklar_Calistay_Raporu_Toplu_Dagitim.pdf)
- İYTE Digital Humanities & AI Lab "scriptott": aims to train open-source HTR models for eight Ottoman script styles with community transcription — [İYTE DBB projects](https://dbb.iyte.edu.tr/projeler.html)
- News reports a Transkribus Ottoman manuscript model at about 90% accuracy, and a VLM-based "Transleyt" system (ta'liq, naskh, ruq'a) claiming up to 96%. Both figures are self-reported and unverified — [AA](https://www.aa.com.tr/tr/kultur/osmanlinin-yazin-dunyasi-yapay-zekayla-gun-yuzune-cikiyor/3378947); [Türkiye Gazetesi](https://www.turkiyegazetesi.com.tr/kultur-sanat/milyonlarca-eser-ve-belge-kultur-dunyasina-kazandirilacak-osmanli-el-yazmalari-yapay-1805454)
- An İSAM article notes that script variety in handwritten Ottoman lowers accuracy and that research is limited — [Osmanlı Araştırmaları](https://osmanliarastirmalari.isam.org.tr/dergi/article/download/1195/1263)
- Ottoman print periodicals (Transkribus): about 6–10% CER — [arXiv 2011.01139](https://arxiv.org/pdf/2011.01139)

### Inferences
- Plan for an iterative loop: run a base model, correct some pages, fine-tune, re-run, repeat. Each new hand or script type (naskh, ta'liq, ruq'a, Maghribi) needs its own fine-tuning data. A single model for the whole archive will give 20–40% CER on unseen hands.
- Turkish yazma collections mix Arabic, Persian and Ottoman Turkish across several script styles, so they are most similar to the MAKHZAN and AraMS-28k settings. Expect results in the Ottoman Kraken (26% CER after fine-tuning on unseen manuscripts) to AraMS (6–25%) range, not the sub-5% single-hand range.
- With human inter-annotator CER at about 2.6% on scientific manuscripts (ATHAAR), a realistic goal for a reading-aid tool is about 5–10% CER plus a review UI. Phoenix/Athar's top-K candidate display is a good design pattern.

### Gaps
- I found no automatic-reading pipeline details for Qatar Digital Library, Princeton Garrett/Yahuda, Leiden, the Library of Alexandria, King Abdulaziz/Saudi collections, Süleymaniye, or Iranian national libraries (Majlis, NLAI). These were not searched exhaustively within the tool budget; absence of evidence here is not proof they don't exist.
- KITAB, Scripta-PSL, Mizan and Ijazat: no specific CER or ground-truth figures found in this pass.
- Exact Muharaf baseline CER and the full RASAM 2 tables: not retrieved because paper hosts were blocked.

## 2. How much ground truth is needed to fine-tune to a new hand (published numbers)

### Takeaway
Published numbers cluster at a few pages (about 2–10 pages, or 150–500 lines) for a large CER drop when starting from a related base model. Getting below 5% takes roughly 800–3,000+ lines per hand or style. Training from scratch needs far more data than fine-tuning.

### Cited Findings
- Kraken docs: about 800 lines for a printed small-alphabet script; manuscripts need more — [Kraken training tutorial](https://kraken.re/6.0.0/tutorials/training.html)
- OpenITI printed Arabic: 800–1,000 lines for over 97.5% accuracy on one typeface — [arXiv 1703.09550](https://www.researchgate.net/publication/315682438_Important_New_Developments_in_Arabographic_Optical_Character_Recognition_OCR)
- Maghribi: 5 pages took CER from 21.24% to 9.99%. A word-based model reached under 5% with 10 pages — [arXiv 2211.16147](https://arxiv.org/abs/2211.16147)
- RASAM 2: fine-tuning on one manuscript took CER from 30.46% to 21.8% — [CEUR Vol-3834](https://ceur-ws.org/Vol-3834/paper35.pdf)
- Ottoman Kraken: 2,757 lines, giving 26.3% CER on unseen manuscripts (cross-manuscript, not same-hand) — [YusufByn/htr-ottoman](https://github.com/YusufByn/htr-ottoman)
- Latin/German medieval (Reul et al. 2022, Calamari/OCR4all): a mixed model from 35 manuscripts and about 12.5k lines gave 6.22% CER out of the box on unseen manuscripts. Fine-tuning on 2, 4 and 32 pages gave 3.27%, 2.58% and 1.65%. Fine-tuning from an out-of-domain model beat training from scratch. The authors consider 2–3% CER sufficient — [arXiv 2201.07661](https://arxiv.org/abs/2201.07661)

### Inferences
- A practical budget per new hand or script style: transcribe about 5–10 pages (about 150–300 lines) for a first fine-tune, then grow to about 1,000 lines through correction loops. Total ground truth for a multi-style Ottoman/Arabic/Persian archive likely reaches 10k+ lines across styles (MAKHZAN plus own data).
- MAKHZAN, RASAM, Muharaf, ATHAAR and AraMS-28k are reusable starting data, so the team does not need to begin from zero.

### Gaps
- No published Arabic-script TrOCR or PyLaia ground-truth-vs-CER curve was found. The VLM LoRA equivalent (how many lines are needed for Qwen-VL fine-tuning on Arabic manuscripts) is also not established in the sources found.

## 3. Running on an M2 MacBook Air: Kraken, VLMs, runtimes, memory and speed

### Takeaway
Kraken and eScriptorium run on an M2 Mac, but Kraken training cannot use the Apple GPU (MPS) and falls back to CPU. That is slow but workable for small fine-tunes; larger training is better done on a rented GPU. Local VLMs are realistic at 2–4B parameters (4-bit) on 8 GB and 7–8B (4-bit) on 16–24 GB through MLX-VLM or llama.cpp. Speed is roughly 15 tok/s for a 7B model on an M2 Air 16 GB, which suggests tens of seconds per page. The fanless Air will throttle on long batches.

### Cited Findings
**Kraken / eScriptorium on Mac**
- Kraken issue #358: recognition training with `-d mps` fails because PyTorch has no MPS implementation of `aten::_ctc_loss`. Kraken 4.0+ uses PyTorch Lightning, which the reporter says did not support MPS. A March 2024 comment confirms it was still broken, and I found no later fix. The workaround is `-d cpu` — [kraken issue #358](https://github.com/mittagessen/kraken/issues/358)
- eScriptorium on Mac: the easiest route is Docker Desktop (Apple silicon build) plus `docker compose`. Penn Libraries says you can train models on a local laptop or desktop — [Penn Libraries: eScriptorium on Mac](https://www.library.upenn.edu/rdds/work/escriptorium-mac)
- A native macOS install uses Homebrew (PostgreSQL, Redis, vips), Django and Celery, then opens at localhost:8000 — [UB-Mannheim wiki](https://github.com/UB-Mannheim/escriptorium/wiki/Installation-on-MacOS)

**VLM runtimes and memory**
- Qwen2.5-VL-7B Q4_K_M on an M2 Air 16 GB: about 15 tok/s decode and about 3.1 s to first token (estimate site, not measured) — [willitrunai](https://willitrunai.com/can-run/qwen-2.5-vl-7b-on-m2-air-16gb). Another estimator gives about 6 tok/s at Q8_0 — [modelpiper](https://modelpiper.com/fit/qwen-qwen2-5-vl-7b-instruct)
- A 2026 MLX vs llama.cpp comparison reports Qwen2.5-VL-7B decode at 28–38 tok/s on MLX (Mac model unspecified, likely higher-end). It recommends at least 16 GB for 3B 4-bit with headroom and 24 GB for 7B 4-bit — [Contra Collective](https://contracollective.com/blog/local-vision-llm-apple-silicon-mlx-qwen-vl-moondream-2026)
- Qwen3-VL-8B MLX 4-bit is a 4.72 GB file (8-bit: 8.70 GB) and is listed as fitting 16 GB Macs — [Xylolabs HF](https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit). Rapid-MLX says Qwen3-VL 2B, 4B and 8B fit a 16 GB Mac — [rapidmlx](https://rapidmlx.com/docs/models/families/qwen)
- Qwen3-VL-4B: about 3.1 GB at Q4_K_M and about 4.3 GB at Q8_0, plus the KV cache (estimates) — [llmrun.dev](https://llmrun.dev/model/qwen-qwen3-vl-4b-instruct); [modelpiper](https://modelpiper.com/fit/qwen-qwen3-vl-4b-instruct)
- llama.cpp has supported Qwen3-VL GGUF since 30 Oct 2025. It needs the model GGUF plus a separate `mmproj` vision encoder file, run with `llama-server -m ... --mmproj ...` or `llama-mtmd-cli`, and works on Metal — [Unsloth Qwen3-VL guide](https://unsloth.ai/docs/models/tutorials/qwen3-how-to-run-and-fine-tune/qwen3-vl-how-to-run-and-fine-tune); [Qwen3-VL-8B GGUF](https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking-GGUF); [llama.cpp multimodal docs](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/docs/multimodal.md)
- Ollama had load failures for some Qwen3-VL GGUFs in late 2025 (Ollama 0.12.9); current status is unconfirmed — [HF discussion](https://huggingface.co/yairpatch/Qwen3-VL-30B-A3B-Thinking-GGUF/discussions/3). LM Studio lists Qwen3-VL — [LM Studio](https://lmstudio.ai/models/qwen/qwen3-vl-8b)
- A related OCR-VLM timing: LightOnOCR-3 4B took about 33 s per page on an M5 Max (grounding mode) — [note.com](https://note.com/tfcxzaqwerds/n/nfbcbaf6f80c8?hl=en)

**Fine-tuning on Mac**
- mlx-vlm supports LoRA and QLoRA fine-tuning (Qwen2.5-VL included). The base model stays quantized and frozen while adapters train in full precision. Use batch size 1 and gradient checkpointing for memory — [mlx-vlm GitHub](https://github.com/Blaizzy/mlx-vlm); [docs mirror](https://www.mintlify.com/yocxy2/mlx-vlm/fine-tuning/overview)
- mlx-tune has an OCR fine-tuning guide for Apple Silicon. By default it freezes the vision encoder and tunes only the language layers — [mlx-tune OCR](https://arahim3.github.io/mlx-tune/ocr.html)

### Inferences
- **8 GB M2 Air:** run Kraken inference (small CTC models) and at most a 2–4B 4-bit VLM (Qwen3-VL-2B/4B, CHURRO-3B) with short context. Not practical for VLM fine-tuning.
- **16 GB:** Qwen2.5-VL-7B or Qwen3-VL-8B at 4-bit for inference. A manuscript page of about 300–600 output tokens at about 10–15 tok/s plus image prefill is roughly 30–90 s per page (my estimate). A 4-bit QLoRA of a 2–4B VLM is possibly feasible but slow.
- **24 GB:** 8B at 8-bit, or a QLoRA of a 7–8B model at batch size 1, is plausible but slow and subject to thermal throttling.
- Freezing the vision encoder (the mlx-tune default) may limit adaptation to unusual Arabic hands, because the visual features are what need to change. This is a risk to test.
- Kraken CPU training on M2 is feasible for fine-tuning on a few thousand lines (hours, not days, judging from model size). For larger training or VLM fine-tuning, renting a cloud GPU (A100/H100 or a 24 GB consumer card) by the hour is likely far faster. Inference can then go back to the Mac (Kraken model, MLX or GGUF export).
- Recommended architecture for "local reading": eScriptorium (Docker) or plain Kraken CLI for segmentation and line HTR on the Mac, plus an optional small local VLM or LLM pass for correction or normalization. Fine-tuning would run on rented GPUs. VLM-only reading is not recommended given the 2026 cross-dataset evidence.

### Gaps
- No measured Kraken inference speed on M2 (CPU or MPS) was found. Whether `ketos train -d mps` works in Kraken 6.x / PyTorch 2.5+ in late 2026 is unconfirmed; only the 2024 status is documented.
- No measured per-page Arabic manuscript OCR timings for Qwen-VL on an M2 Air were found; all tok/s figures are estimator-site numbers.
- Not researched for lack of budget: Core ML / ONNX Runtime CoreML EP benchmarks for HTR models.

## 4. Open-source desktop or local-first tools wrapping OCR/HTR for archives

### Takeaway
eScriptorium (Kraken), self-hosted in Docker on the laptop, is the most mature local-first, browser-based Arabic-script HTR and annotation environment. OCR4all/Calamari is the main alternative used in the medieval-manuscript ground-truth literature. Transkribus is cloud-only.

### Cited Findings
- eScriptorium runs locally on a Mac via Docker or a native install and supports local training — [Penn Libraries](https://www.library.upenn.edu/rdds/work/escriptorium-mac); [UB-Mannheim wiki](https://github.com/UB-Mannheim/escriptorium/wiki/Installation-on-MacOS)
- OCR4all and LAREX handle segmentation and ground-truth production, and Calamari handles recognition, in an iterative correct-train-apply loop — [Reul et al. 2022 slides (DAS 2022)](https://das2022.univ-lr.fr/wp-content/uploads/OS-slides/19.pdf); [arXiv 2201.07661](https://arxiv.org/abs/2201.07661)
- HTR-United catalogues open HTR ground-truth datasets — [HTR-United](https://github.com/HTR-United/htr-united/blob/master/htr-united.yml)
- The Waraqa release mentioned by the user is printed-book OCR (ONNX, CPU), not manuscripts (from the tweet text the user supplied; no separate source checked).

### Inferences
- A practical local stack on an M2 Air: eScriptorium in Docker (annotation, segmentation, review UI), the Kraken CLI for batch runs, and MLX-VLM or llama.cpp for an optional VLM correction or second-opinion pass.

### Gaps
- I did not find a polished native macOS GUI app dedicated to Arabic-script manuscript HTR. Apple's Vision framework Arabic OCR quality on manuscripts was not researched.
