# One language model for all languages
Shared encoder/decoder + ISO language embedding + tone/IPA input + LoRA adapter per language.
Yoruba first (tone marks, ẹ/ọ/ṣ), then Hausa/Igbo/Swahili and BibleTTS/Common Voice/FLEURS languages.
Self-improvement loop: licensed-data refresh -> retrain adapter -> eval gates -> admin-approved release. No automatic deployment.
