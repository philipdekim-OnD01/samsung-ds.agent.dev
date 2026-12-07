"""Offline synthetic retrieval and tool dispatch starter."""
import argparse, collections, json, math, re
from pathlib import Path
DATA = json.loads(Path(__file__).with_name("materials.json").read_text(encoding="utf-8"))
DOCS, EVENTS = DATA["documents"], DATA["events"]
def tokens(text):
    return re.findall(r"[\w-]+", text.lower())
def search(query, method="hybrid"):
    q = set(tokens(query))
    counts = [collections.Counter(tokens(d["text"])) for d in DOCS]
    avg = sum(sum(c.values()) for c in counts) / len(counts)
    ranked = []
    for d,c in zip(DOCS,counts):
        overlap = sum(c[t] > 0 for t in q)
        bm25 = 0.0
        for t in q:
            df = sum(x[t] > 0 for x in counts)
            f = c[t]
            bm25 += math.log(1+(len(counts)-df+0.5)/(df+0.5))*f*2.2/(f+1.2*(0.25+0.75*sum(c.values())/avg))
        score = {"overlap":overlap,"bm25":bm25,"hybrid":overlap+bm25}[method]
        if score > 0:
            ranked.append({"score":round(score,4),**d})
    return sorted(ranked,key=lambda x:x["score"],reverse=True)[:3]
def lot_lookup(lot):
    return [e for e in EVENTS if e["lot"] == lot]
def call_tool(name, arguments):
    if name != "lot_lookup":
        raise ValueError("tool not allowed")
    return lot_lookup(**arguments)
def factory():
    return [{"lot":e["lot"],"decision":"investigate","tool_result":call_tool("lot_lookup",{"lot":e["lot"]}),"conclusion":"Simulated anomaly; cause not established."} for e in EVENTS if e["pressure"]>120]
def selftest():
    assert search("etch pressure")[0]["id"] == "D1"
    assert not search("unmatchedxyz")
    assert len(call_tool("lot_lookup",{"lot":"LOT-002"})) == 1
    assert factory()[0]["lot"] == "LOT-002"
    print("4 checks passed (offline synthetic starter)")
def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="mode",required=True)
    s=sub.add_parser("search");s.add_argument("query");s.add_argument("--method",choices=["overlap","bm25","hybrid"],default="hybrid")
    t=sub.add_parser("tool");t.add_argument("lot")
    sub.add_parser("factory");sub.add_parser("selftest")
    a=p.parse_args()
    if a.mode=="selftest":
        selftest();return
    result=search(a.query,a.method) if a.mode=="search" else call_tool("lot_lookup",{"lot":a.lot}) if a.mode=="tool" else factory()
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
