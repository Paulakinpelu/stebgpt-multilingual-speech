import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from steb_speech import manifest, lexicon, evaluate, adapter
def test_manifest_licences():
    m=manifest.load(); assert manifest.check(m)==[]
    assert any(d["id"]=="common-voice-yo-28" and d["licence"]=="CC0-1.0" for d in m["datasets"])
def test_lexicon_tones():
    r=lexicon.lookup("Ẹ n lẹ́"); assert r["known"] and r["has_subdot"] and "high" in r["tones"]
def test_eval():
    assert evaluate.wer("a b","a b")==0
    assert evaluate.tone_error("báwo","bawo")>0
def test_adapter_dormant():
    a=adapter.SpeechAdapter(checkpoint=None); assert a.status()["ready"] is False
def test_bibletts_prepare(tmp_path=None):
    import tempfile, pathlib
    from steb_speech import bibletts
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/"train"/"GEN"; p.mkdir(parents=True)
        (p/"1.txt").write_text("Ẹ n lẹ́, báwo ni?",encoding="utf-8")
        (p/"1.flac").write_bytes(b"x")
        s=bibletts.prepare(d, pathlib.Path(d)/"out")
        assert s["counts"]["train"]==1 and s["licence"]=="CC-BY-SA-4.0"
