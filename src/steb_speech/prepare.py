"""Prepare licensed corpora into train/dev/test JSONL. Official sources only."""
import argparse, json, pathlib
def rows_from_tsv(path, language, source):
    import csv
    with open(path,encoding="utf-8") as f:
        for r in csv.DictReader(f,delimiter="\t"):
            if r.get("sentence") and r.get("path"):
                yield {"audio":r["path"],"text":r["sentence"],"language":language,"source":source}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("tsv"); ap.add_argument("--language",default="yor")
    ap.add_argument("--source",default="common-voice"); ap.add_argument("--out",default="data/prepared.jsonl")
    a=ap.parse_args(); rows=list(rows_from_tsv(a.tsv,a.language,a.source))
    pathlib.Path(a.out).write_text("\n".join(json.dumps(r,ensure_ascii=False) for r in rows),encoding="utf-8")
    print(len(rows),"rows ->",a.out)
if __name__=="__main__": main()
