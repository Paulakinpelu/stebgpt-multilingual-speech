# StebGPT Yoruba TTS — BibleTTS upgrade
Created by Steban Infotech.
- Training data: Masakhane BibleTTS Yoruba, OpenSLR SLR129 (33.3h aligned, 10,228 verses, single studio reader, 48kHz), Meyer et al., Interspeech 2022; derived from Biblica open.bible Yoruba recordings/text.
- Licence: CC BY-SA 4.0 — attribution + share alike. Derived weights published under CC BY-SA 4.0. Biblica attribution retained; no Biblica trademark in derivatives.
- Not voice cloning: a Yoruba TTS voice trained on the licensed corpus; no claim to clone any person.
- Tone evaluation: tone-sensitive vs tone-insensitive CER (src/steb_speech/evaluate.py), diacritic accuracy, native-speaker MOS gate before release claim.
- Training: training/kaggle_train_yoruba_vits.py (free Kaggle T4, Coqui VITS, 22050Hz).
