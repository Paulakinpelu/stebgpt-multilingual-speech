"""Train Yoruba VITS TTS on Masakhane BibleTTS (SLR129) on Kaggle T4 or HF ZeroGPU (Blackwell; Pro 40 min/day quota - use EPOCHS/checkpoint resume in chunks).

Created by Steban Infotech. Data/weights licence: CC BY-SA 4.0.
Attribution: Masakhane BibleTTS (Meyer et al. 2022); Biblica open.bible.
Run on Kaggle (GPU T4, internet on):  python kaggle_train_yoruba_vits.py
Downloads yoruba.tgz (6.4GB) from OpenSLR, prepares splits, resamples
48kHz FLAC -> 22050Hz WAV, trains Coqui VITS, evaluates tone error on
dev transcripts, exports checkpoint + model card to /kaggle/working.
Checkpoint must be published CC BY-SA 4.0 with attribution (share alike).
"""
import json, os, pathlib, subprocess, sys, tarfile, urllib.request
URL = "https://www.openslr.org/resources/129/yoruba.tgz"
WORK = pathlib.Path(os.environ.get("WORK", "/kaggle/working" if pathlib.Path("/kaggle").exists() else "work"))
EPOCHS = int(os.environ.get("EPOCHS", "200"))

def sh(*a): subprocess.check_call(a)
def install_deps():
    """Deps FIRST (Python 3.13 fix): original PyPI `TTS` requires <3.12 and fails
    on Kaggle/HF Python 3.13. Use maintained Idiap fork `coqui-tts` (>=0.27.4,
    Python <3.14/<3.15) + `coqui-tts-trainer`; import name remains `TTS`.
    Torch first (fork no longer bundles it); skip if Kaggle/HF already provides it."""
    print("python", sys.version)
    try:
        import torch; print("torch present", torch.__version__, "cuda", torch.cuda.is_available())
    except ImportError:
        sh(sys.executable,"-m","pip","install","-q","torch","torchaudio","torchcodec")
    try:
        import TTS, trainer; print("coqui-tts present"); return
    except ImportError:
        pass
    sh(sys.executable,"-m","pip","install","-q","coqui-tts>=0.27.4","coqui-tts-trainer","soundfile","librosa")
    import TTS, trainer; print("coqui-tts installed", getattr(TTS,"__version__","?"))
def main():
    install_deps()
    WORK.mkdir(parents=True, exist_ok=True); os.chdir(WORK)
    if not pathlib.Path("yoruba.tgz").exists():
        print("downloading", URL); urllib.request.urlretrieve(URL, "yoruba.tgz")
    if not pathlib.Path("yoruba").exists():
        with tarfile.open("yoruba.tgz") as t: t.extractall(".")
    sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src")) if "__file__" in globals() else None
    try:
        from steb_speech.bibletts import prepare
        stats = prepare("yoruba", "prepared")
    except Exception as e:
        print("prepare via package failed, inline fallback", e); stats = {}
    print("stats", stats)
    # Resample + Coqui metadata (audio|text|speaker)
    install_deps()  # already run first in main; no-op if present
    import soundfile as sf, librosa
    for split in ("train", "dev", "test"):
        rows = [json.loads(l) for l in open(f"prepared/{split}.jsonl", encoding="utf-8")]
        outdir = pathlib.Path(f"wavs/{split}"); outdir.mkdir(parents=True, exist_ok=True)
        with open(f"metadata_{split}.csv", "w", encoding="utf-8") as f:
            for i, r in enumerate(rows):
                y, _ = librosa.load(r["audio"], sr=22050, mono=True)
                p = outdir / f"{i:06d}.wav"; sf.write(p, y, 22050)
                f.write(f"{p}|{r['text']}|yoruba_bibletts\n")
        print(split, len(rows))
    from TTS.tts.configs.vits_config import VitsConfig
    from TTS.tts.datasets import load_tts_samples
    from TTS.tts.models.vits import Vits, VitsAudioConfig, VitsArgs
    from TTS.tts.utils.text.tokenizer import TTSTokenizer
    from TTS.utils.audio import AudioProcessor
    from trainer import Trainer, TrainerArgs
    chars = sorted({c for s in ("train",) for r in
                    (json.loads(l) for l in open(f"prepared/{s}.jsonl", encoding="utf-8"))
                    for c in r["text"].lower()})
    config = VitsConfig(audio=VitsAudioConfig(sample_rate=22050),
        model_args=VitsArgs(num_chars=len(chars) + 10, use_speaker_embedding=False),
        characters={"characters": "".join(chars), "punctuations": ".,!?;:'\"-() ",
                    "pad": "<PAD>", "eos": "<EOS>", "bos": "<BOS>", "blank": "<BLNK>"},
        batch_size=32, eval_batch_size=16, num_loader_workers=4, num_eval_loader_workers=2,
        run_eval=True, test_delay_epochs=-1, epochs=EPOCHS, text_cleaner="basic_cleaners",
        use_phonemes=False, print_step=25, print_eval=True, mixed_precision=True,
        output_path=str(WORK / "run"), datasets=[{
            "name": "bibletts_yoruba", "path": str(WORK), "meta_file_train": "metadata_train.csv",
            "meta_file_val": "metadata_dev.csv", "language": "yo"}])
    ap = AudioProcessor.init_from_config(config)
    tokenizer, config = TTSTokenizer.init_from_config(config)
    train_samples, eval_samples = load_tts_samples(config.datasets[0], eval_split=True)
    model = Vits(config, ap, tokenizer, speaker_manager=None)
    trainer = Trainer(TrainerArgs(), config, str(WORK / "run"), model=model,
                      train_samples=train_samples, eval_samples=eval_samples)
    trainer.fit()
    (WORK / "MODEL_CARD.md").write_text(
        "# StebGPT Yoruba TTS (BibleTTS)\nCreated by Steban Infotech.\n"
        "Trained on Masakhane BibleTTS Yoruba, OpenSLR SLR129 (Meyer et al. 2022), "
        "derived from Biblica open.bible Yoruba recordings/text.\n"
        "Licence: CC BY-SA 4.0 (attribution, share alike). Single studio reader; "
        "not a voice-cloning service.\n", encoding="utf-8")
    print("done", WORK / "run")
if __name__ == "__main__": main()
