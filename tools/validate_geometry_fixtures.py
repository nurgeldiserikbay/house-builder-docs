"""Reference checks for selected arithmetic and graph fixtures, not the game engine."""
import json
import math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def area2(poly):
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1])))
def opening_overlap(a,b):
    return max(a["offsetMm"],b["offsetMm"]) < min(a["offsetMm"]+a["widthMm"],b["offsetMm"]+b["widthMm"]) and max(a["sillMm"],b["sillMm"]) < min(a["sillMm"]+a["heightMm"],b["sillMm"]+b["heightMm"])
def evaluate(c):
    kind=c["kind"]
    if kind=="openings":
        openings=c["openings"]
        for o in openings:
            if o["offsetMm"]<0 or o["sillMm"]<0 or o["widthMm"]<=0 or o["heightMm"]<=0 or o["offsetMm"]+o["widthMm"]>c["wallLengthMm"] or o["sillMm"]+o["heightMm"]>c["wallHeightMm"]:
                return {"valid":False,"error":"OPENING_OUTSIDE_WALL"}
        if any(opening_overlap(a,b) for i,a in enumerate(openings) for b in openings[i+1:]):
            return {"valid":False,"error":"OPENING_CONFLICT"}
        return {"valid":True,"netSideAreaMm2":c["wallLengthMm"]*c["wallHeightMm"]-sum(o["widthMm"]*o["heightMm"] for o in openings)}
    if kind=="wallSplit":
        s=c["splitMm"]
        if any(o["offsetMm"]<s<o["offsetMm"]+o["widthMm"] for o in c["openings"]):
            return {"valid":False,"error":"OPENING_CONFLICT"}
        return {"valid":True,"newOffsetMm":c["openings"][0]["offsetMm"]-s}
    if kind=="slab":
        twice=area2(c["outer"])-sum(area2(h) for h in c["holes"])
        assert twice>0 and twice%2==0
        return {"valid":True,"netAreaMm2":twice//2}
    if kind=="roof":
        p=c["footprint"]
        if c["roofType"]=="flat":
            return {"valid":True,"projectedAreaMm2":area2(p)//2}
        xs={v[0] for v in p}; zs={v[1] for v in p}
        if len(p)!=4 or len(xs)!=2 or len(zs)!=2 or len({tuple(v) for v in p})!=4:
            return {"valid":False,"error":"UNSUPPORTED_ROOF_FOOTPRINT"}
        length=max(xs)-min(xs); width=max(zs)-min(zs)
        assert c["ridgeAxis"]=="X" and c["overhangMm"]==0 and width%2==0
        square=(width//2)**2+c["riseMm"]**2
        slope=math.isqrt(square)
        assert slope*slope==square
        return {"valid":True,"ridgeLengthMm":length,"slopeLengthMm":slope,"roofAreaMm2":2*length*slope}
    if kind=="support":
        graph={n:[] for n in c["nodes"]}
        for child,parent in c["edges"]:
            graph[child].append(parent)
        visiting=set(); done=set()
        def cycle(n):
            if n in visiting: return True
            if n in done: return False
            visiting.add(n)
            if any(cycle(p) for p in graph[n]): return True
            visiting.remove(n); done.add(n)
            return False
        if any(cycle(n) for n in graph): return {"valid":False,"error":"SUPPORT_CYCLE"}
        def rooted(n):
            return n in c["roots"] or any(rooted(p) for p in graph[n])
        if not all(rooted(n) for n in graph): return {"valid":False,"error":"MISSING_SUPPORT"}
        return {"valid":True}
    raise ValueError(kind)
def main():
    data=json.loads((ROOT/"fixtures/geometry/structures.v1.json").read_text(encoding="utf-8"))
    assert data["fixtureVersion"]==1 and len(data["cases"])==13
    assert len({c["id"] for c in data["cases"]})==13
    for case in data["cases"]:
        result=evaluate(case)
        assert result==case["expected"], (case["id"],result,case["expected"])
        print(case["id"],"reference result matches")
    print("13 reference checks passed; production geometry, polygon validity and support coverage NOT tested")
if __name__=="__main__":
    main()
