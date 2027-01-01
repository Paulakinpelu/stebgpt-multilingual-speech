"""Yoruba tone/diacritic-aware normalisation and seed pronunciation lexicon.
Seed entries are common greetings written for this project; expand from licensed corpora only."""
import unicodedata, re, sys
LEXICON={
 "ẹ n lẹ́": "ɛ̄ ŋ lɛ́", "báwo ni": "báwō nī", "ẹ ṣé": "ɛ̄ ʃé",
 "káàbọ̀": "káàbɔ̀", "òdàbọ̀": "òdàbɔ̀", "pẹ̀lẹ́": "kpɛ̀lɛ́",
 "àlàáfíà": "àlàáfíà", "ìfẹ́": "ìfɛ́", "ọmọ": "ɔmɔ", "ilé": "īlé",
 "omi": "ōmī", "oúnjẹ": "ōúndʒɛ", "àbúrò": "àbúrò", "ẹ̀gbọ́n": "ɛ̀ɡbɔ́n",
}
def normalise(text):
    t=unicodedata.normalize("NFC", text.strip().lower())
    return re.sub(r"\s+", " ", t)
def tones(text):
    out=[]
    for ch in unicodedata.normalize("NFD", text):
        if ch=="\u0301": out.append("high")
        elif ch=="\u0300": out.append("low")
        elif ch=="\u0304": out.append("mid")
    return out
def lookup(text):
    t=normalise(text).strip("?.!")
    return {"text":t,"ipa":LEXICON.get(t),"tones":tones(t),
            "has_subdot":any(c in t for c in "ẹọṣ"),"known":t in LEXICON}
if __name__=="__main__":
    print(lookup(" ".join(sys.argv[1:]) or "Ẹ n lẹ́"))
