"""StebGPT integration adapter: one multilingual model, per-language adapters.
Dormant until a trained checkpoint is configured; never fabricates audio."""
import os
LANGUAGES={"yor":"Yoruba","hau":"Hausa","ibo":"Igbo","swa":"Swahili","ewe":"Ewe","lin":"Lingala","twi":"Twi","amh":"Amharic","wol":"Wolof","zul":"Zulu","xho":"Xhosa","eng":"English"}
class SpeechAdapter:
    def __init__(self, checkpoint=None):
        self.checkpoint=checkpoint or os.environ.get("STEB_SPEECH_CHECKPOINT")
    @property
    def ready(self): return bool(self.checkpoint)
    def status(self):
        return {"ready":self.ready,"checkpoint":self.checkpoint,"languages":LANGUAGES,
                "note":"Created by Steban Infotech. Train via configs/ then set STEB_SPEECH_CHECKPOINT."}
    def synthesise(self,text,language="yor"):
        if language not in LANGUAGES: raise ValueError(f"unsupported language {language}")
        if not self.ready: raise RuntimeError("no trained checkpoint configured; adapter dormant")
        raise NotImplementedError("wire checkpoint runtime (VITS) here")
