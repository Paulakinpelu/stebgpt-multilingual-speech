# Evaluation gates before any release claim
1. ASR: WER/CER per language on speaker-disjoint FLEURS/Common Voice test.
2. Yoruba pronunciation: tone-error rate, diacritic accuracy, minimal-pair test (e.g. tone-distinguished words).
3. TTS: native-speaker MOS (>=20 raters/language), intelligibility CER via independent ASR.
4. Licence audit of every training file against data/manifest.json.
No checkpoint = no trained-model claim.
