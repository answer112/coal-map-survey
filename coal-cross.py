"""From window status to traceable differences.
Usage: python -I -B coal-cross.py coal-direct.zip [coal-stability.zip]
One input suffices for the table. Add the second for the merger directions.
All files are read locally. No third-party package or model is needed.
"""
from pathlib import Path
import hashlib,json,sys,zipfile
if not __debug__ or len(sys.argv) not in (2,3):
    raise ValueError(__doc__)
archive=Path(sys.argv[1])
assert hashlib.sha256(archive.read_bytes()).hexdigest()=="4f0d1c8df05e41db0ef24125fb374b0486b947a7a121656bef4aae61eb16beac"
def key(r):return r["stem"]+"/"+str(r["peak"])
cols=["n","matched","q","u","strict","final"]
with zipfile.ZipFile(archive) as z:
    sizes=json.loads(z.read("size74.json"))
    for pool,src in (("main","abstain74.json"),("held","held74.json")):
        d=json.loads(z.read(src))
        i=d["method_order"].index("window")
        reason={t+"/"+str(k):int(c) for t,row in d["status"].items() for k,c in enumerate(row[i],1)}
        refs={key(r):r for r in sizes[pool]["records"]}
        assert refs.keys()==reason.keys() and len(refs)==d["totals"]["peaks"]
        matched={k for k,r in refs.items() if r["matched"]}
        print(pool,"Known pair by Window status: status, n, initial matches, both boxes, aligned, aligned with any support")
        for j,name in enumerate(("kept","lost","merged","indirect","total")):
            ks={k for k,v in reason.items() if v==j or j==4}
            initial=ks&matched
            boxes={k for k in initial if refs[k]["both"]}
            aligned={k for k in boxes if refs[k]["masks"]}
            positive={k for k in aligned if refs[k]["supported"]>0}
            print(name,*(len(x) for x in (ks,initial,boxes,aligned,positive)))
        if pool=="main" and len(sys.argv)==3:
            other=Path(sys.argv[2])
            assert hashlib.sha256(other.read_bytes()).hexdigest()=="8174e3bbc438ad86064c61d1a6ba1f187262a0ebe3d3ac1e33a4925a8b790396"
            with zipfile.ZipFile(other) as st:
                event=json.loads(st.read("partners69.json"))["records"]
            have={key(r) for r in event}
            assert len(event)==len(have) and have=={k for k in matched if reason[k]==2}
            print("Requests with merger, records, retaining both boxes, aligned, nonzero support, largest supported patch")
            for n in (1,2):
                sub=[refs[key(r)] for r in event if sum(bool(v) for v in r["partners"])==n]
                print(n,len(sub),sum(r["both"] for r in sub),sum(r["both"] and r["masks"] for r in sub),
                      sum(r["supported"]>0 for r in sub),max(r["supported"] for r in sub))
                if n==2:assert all(not r["supported"] for r in sub)
        print("pool threshold method Window",*cols)
        for threshold in (64,16):
            stages={}
            for m in ("pair","region"):
                q={key(r):r for r in d["records"] if r["method"]==m and r["area"]>=threshold}
                assert all((k in matched)==r["matched"] for k,r in q.items())
                u={k for k,r in q.items() if r["supported"]>=threshold}
                s={k for k,r in q.items() if r["strict"]}
                a=stages[m]=[set(refs),matched,set(q),u,s,s&u]
                assert all(len(a[j])==d["thresholds"][str(threshold)]["screen"][m][cols[j]] for j in range(2,6))
                if m=="pair":
                    assert set(q)=={k for k,r in refs.items() if r["area"]>=threshold}
                    assert u=={k for k,r in refs.items() if r["supported"]>=threshold}
                for j,name in enumerate(("kept","lost","merged","indirect")):
                    keys={k for k,v in reason.items() if v==j}
                    assert len(keys)==d["compliance"]["window"][name]
                    print(pool,threshold,m,name,*(len(keys&ids) for ids in a))
                    if m=="pair" and j and keys&a[-1]:print(" Final keys",*sorted(keys&a[-1]))
            for name,p,r in zip(cols,*stages.values()):
                if threshold==64 or name in ("strict","final"):assert p==r
                if p!=r:print(" ",name,"pair only",sorted(p-r),"region only",sorted(r-p))
