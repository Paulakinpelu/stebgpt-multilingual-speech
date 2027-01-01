# StebGPT Multilingual Speech

Created by Steban Infotech.

Open-source pipeline for building **one multilingual speech model** (ASR + TTS) starting with proper Yoruba pronunciation — tone marks, sub-dot letters (ẹ ọ ṣ) and native-speaker evaluation — then Hausa, Igbo, Swahili and other languages through language embeddings and per-language adapters on a shared backbone.

## Principles
- **Licensed data only.** No scraping of copyrighted audio. Every dataset in `data/manifest.json` records licence, source URL, hours, speakers and redistribution terms, verified 1 Jan 2027.
- **Code MIT; data keeps its own licence.** CC BY-SA data (OpenSLR SLR86, BibleTTS SLR129) means derived model weights must be shared alike with attribution. CC0 (Common Voice) and CC BY 4.0 (FLEURS) data are separated in the manifest so a permissive track and a share-alike track can be trained independently.
- **No voice cloning** of dataset speakers; consent terms for some readers are undocumented.
- StebGPT private code/data are **not** in this repository. StebGPT consumes a trained adapter through `src/steb_speech/adapter.py`.

## Verified Yoruba sources (1 Jan 2027)
| Dataset | Hours | Speakers | Licence | Use |
|---|---|---|---|---|
| Mozilla Common Voice Scripted Speech 28.0 Yoruba | 8.42 recorded / 5.97 validated | 142 | CC0-1.0 (no speaker identification; no re-hosting) | ASR, pronunciation |
| OpenSLR SLR86 crowdsourced Yoruba | ~4.1 | 36 | CC BY-SA 4.0 | ASR/TTS |
| Masakhane BibleTTS Yoruba (OpenSLR SLR129) | 33.3 aligned / 93.6 unaligned | 1 studio | CC BY-SA 4.0 (+ Biblica attribution terms) | TTS |
| Google FLEURS Yoruba | ~10 train | multiple | CC BY 4.0 | ASR eval/train |
| Meta MMS-TTS Yoruba weights | — | 1 | CC BY-NC 4.0 | research baseline only, **not commercial** |

Other languages use the same manifest pattern: Common Voice (CC0) and FLEURS (CC BY 4.0) cover Hausa, Igbo, Swahili, Twi, Ewe, Lingala, Amharic, Wolof, Zulu, Xhosa and 100+ more; BibleTTS adds aligned TTS for Hausa, Ewe, Lingala, Akuapem/Asante Twi.

## Architecture — one model, many languages
Shared wav2vec2/Conformer-style encoder + VITS-style decoder, conditioned on:
- `language_id` embedding (ISO 639-3),
- tone/diacritic-aware grapheme + IPA input (`lexicon/`),
- per-language LoRA/adapter modules so a new language is an adapter, not a new model,
- speaker embedding only from consented speakers.

Training stages: (1) multilingual ASR fine-tune, (2) Yoruba tone-pronunciation TTS fine-tune, (3) adapter expansion per language, (4) native-speaker MOS + tone-error evaluation before any release claim.

## Quick start
```bash
python -m pip install -e .
python -m steb_speech.manifest --check
python -m steb_speech.lexicon "Ẹ n lẹ́, báwo ni?"
python -m pytest -q
```
Dataset download scripts fetch from official sources only and verify licence metadata before use; Common Voice requires accepting Mozilla Data Collective terms (no re-hosting).

## Evaluation
WER/CER per language, Yoruba tone-error rate (tone-mark-insensitive vs tone-sensitive CER), diacritic accuracy, native-speaker MOS. See `docs/evaluation.md`. No model is claimed trained until a checkpoint + eval report exist.

## Licence
Code: MIT (see LICENSE). Datasets and derived weights: see `data/manifest.json` and `docs/licences.md`.
