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
