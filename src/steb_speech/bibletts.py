"""Masakhane BibleTTS Yoruba (OpenSLR SLR129, CC BY-SA 4.0) preparation.

Created by Steban Infotech. Attribution: Masakhane BibleTTS corpus
(Meyer et al., Interspeech 2022), derived from Biblica open.bible
Yoruba recordings/text. Derived weights: CC BY-SA 4.0, share alike.
No voice cloning claim: single studio reader, consent terms for
cloning undocumented; model is a Yoruba TTS voice, not a clone service.
"""
import collections, json, pathlib, re, unicodedata
URL = "https://www.openslr.org/resources/129/yoruba.tgz"
LICENCE = "CC-BY-SA-4.0"
ATTRIBUTION = ("Masakhane BibleTTS Yoruba (OpenSLR SLR129), Meyer et al. 2022; "
               "source recordings/text: Biblica open.bible Yoruba. CC BY-SA 4.0.")

def iter_pairs(root):
    """Yield (split, audio_path, text) from extracted yoruba/ tree.
    Layout: <split>/<book>/*.flac with matching .txt transcript per verse."""
    root = pathlib.Path(root)
    for txt in sorted(root.rglob("*.txt")):
        audio = txt.with_suffix(".flac")
        if not audio.exists():
            audio = txt.with_suffix(".wav")
        if not audio.exists():
            continue
        text = unicodedata.normalize("NFC", txt.read_text(encoding="utf-8", errors="ignore").strip())
        if not text:
            continue
        parts = txt.parts
        split = next((p for p in parts if p in ("train", "dev", "test")), "train")
        yield split, str(audio), text

def prepare(root, out_dir):
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    counts = collections.Counter(); vocab = collections.Counter()
    handles = {s: open(out / f"{s}.jsonl", "w", encoding="utf-8") for s in ("train", "dev", "test")}
    try:
        for split, audio, text in iter_pairs(root):
            handles[split].write(json.dumps(
                {"audio": audio, "text": text, "language": "yor",
                 "source": "bibletts-yo-slr129", "licence": LICENCE},
                ensure_ascii=False) + "\n")
            counts[split] += 1
            vocab.update(re.findall(r"[^\W\d_]+", text.lower(), flags=re.UNICODE))
    finally:
        for h in handles.values(): h.close()
    (out / "vocab.json").write_text(json.dumps(
        {"attribution": ATTRIBUTION, "licence": LICENCE,
         "words": dict(vocab.most_common())}, ensure_ascii=False), encoding="utf-8")
    stats = {"counts": dict(counts), "vocab_size": len(vocab),
             "attribution": ATTRIBUTION, "licence": LICENCE}
    (out / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    return stats

if __name__ == "__main__":
    import sys
    print(prepare(sys.argv[1] if len(sys.argv) > 1 else "yoruba",
                  sys.argv[2] if len(sys.argv) > 2 else "data/bibletts-yoruba"))
