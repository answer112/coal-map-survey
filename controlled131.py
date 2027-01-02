"""Evaluate four material groups with three wording variants each with the original empty reference.

Uses the released source kit, fitted heads and Qwen3-VL-4B-Instruct.
No labels or model updates. See README.md for arguments and ordering.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time

for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np

TOKENIZER = "a5d85b6dcc535e6b93115a9ef287e6132fdbf30270da6218194ba742261173c7"
SLOTS=["", "the area of interest", "an open mining pit", "a coal gangue heap"]
REQUESTS=["coal mine waste heaps","piles of coal extraction waste","a spoil tip at a coal mine",
          "a heap of spoil from coal mining","waste dumps left by coal mining","deposits of waste from coal mines",
          "the coal mine refuse pile","a mound of colliery waste"]
def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def digest(x):
    return hashlib.sha256(x.tobytes()).hexdigest()


def tokens(strings, tokenizer):
    def ids(s):
        return tokenizer.encode(s, add_special_tokens=False).ids
    left, right = ids("\nLocate"), ids(". Mark the regions.")
    tokens, masks, lengths = [], [], []
    for value in strings:
        slot = ids(" "+value) if value else []
        n = 12-len(slot)
        if n < 0:
            raise ValueError("A phrase exceeds the original 12-token slot: "+value)
        tokens.append(left+slot+[0]*n+right)
        masks.append([1]*(len(left)+len(slot))+[0]*n+[1]*len(right))
        lengths.append(len(slot))
    return dict(strings=strings,tokens=tokens,masks=masks,lengths=lengths)



NEW=["the heap of coal gangue","the pile of coal gangue","the mound of coal gangue","the heap of coal mining waste","the pile of coal mining waste","the mound of coal mining waste","the heap of colliery spoil","the pile of colliery spoil","the mound of colliery spoil","the heap of waste rock from a coal mine","the pile of waste rock from a coal mine","the mound of waste rock from a coal mine"]

def main(args):
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    root=args.source.resolve()
    sys.path.insert(0,str(root/"plan/anchor56"))
    from settings import sha,get_rgb
    from response import unit
    sys.path.pop(0)
    from tokenizers import Tokenizer
    tokpath=Path(os.environ["COAL_QWEN"])/"tokenizer.json"
    assert sha(tokpath)==TOKENIZER
    bank=tokens(['','']+REQUESTS[:2]+NEW,Tokenizer.from_file(str(tokpath)))
    args.out.mkdir(parents=True,exist_ok=True)
    with np.load(root/"parameters/residual-clear.npz") as f:
        base=f["coal"]
    groups=read_json(args.geo/"groups69.json")["10000"]
    heads=[]
    for g in range(4):
        with np.load(args.geo/f"head69_{g}.npz") as f:
            heads.append(f["coal"])
    sys.path.insert(0,str(root/"plan/paired33"))
    import query36 as q
    torch = q.torch
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.benchmark = False
    m=q.Fine(str(tokpath.parent),512)
    queries = torch.tensor(bank["tokens"],device="cuda",dtype=torch.long)
    masks = torch.tensor(bank["masks"],device="cuda",dtype=torch.long)
    width = queries.size(1)
    pos = torch.arange(m.prefix.size(1),m.prefix.size(1)+width,device="cuda")
    m.ids = torch.arange(8,device="cuda")
    m.ends = torch.full((8,),width-1,dtype=torch.long,device="cuda")
    def decode(ids,valid,kv,delta):
        private = q.copy_kv(kv,"cuda")
        private.batch_repeat_interleave(8)
        mask = torch.cat((torch.ones((8,m.prefix.size(1)),device="cuda",dtype=torch.long),valid),dim=1)
        m.cache.clear()
        m.net.language_model(input_ids=ids,past_key_values=private,cache_position=pos,
            position_ids=(pos[None]+delta).expand(8,-1),attention_mask=mask,use_cache=True)
        a = torch.cat([m.cache[layer] for layer in q.LAYERS],dim=-1)
        assert a.shape==(8,256,288) and kv.get_seq_length()==m.prefix.size(1)
        return a.float()


    start=time.monotonic()
    with torch.inference_mode():
        for pool,split,path in [("main","val",args.bank/"new63.npz"),("held","train",args.local/"new81.npz")]:
            with np.load(path,allow_pickle=False) as f:
                stems=f["stems"]
                scores=f["scores"][:,:8]
            obs=read_json(args.package/("checks127-"+pool+".json"))
            keep=[i for i,t in enumerate(stems) if obs[str(t)][1]>0]
            stems=stems[keep]
            scores=scores[keep]
            if args.limit:
                stems=stems[:args.limit]
            folder=args.out/pool
            folder.mkdir(exist_ok=True)
            for i,t in enumerate(stems):
                dest=folder/(str(t)+".npz")
                w=base if pool=="main" else heads[groups[str(t)]]
                if dest.exists():
                    with np.load(dest,allow_pickle=False) as f:
                        assert np.array_equal(scores[i,:2],f["reference"])
                        assert f["signature"].item()==sha(__file__)
                    continue
                arr=np.ascontiguousarray(get_rgb(args.images/split/(str(t)+".tif")).transpose(1,2,0))
                m.cache.clear()
                kv=m.net(input_ids=m.prefix,pixel_values=q.vision_input(arr),image_grid_thw=m.grid,use_cache=True).past_key_values
                delta=m.net.rope_deltas.clone()
                layers=[decode(queries[j:j+8],masks[j:j+8],kv,delta) for j in (0,8)]
                a=torch.cat(layers,dim=0).half().cpu().numpy().astype(np.float32)
                del kv
                assert np.isfinite(a).all() and np.array_equal(a[0],a[1])
                z=unit(a[2:]-a[:1])
                raw=(z@w[:-1]+w[-1]).reshape(14,16,16)
                assert np.array_equal(raw[:2],scores[i,:2]),(pool,t,np.max(np.abs(raw[:2]-scores[i,:2])))
                with dest.open("xb") as f:
                    np.savez(f,raw=raw[2:],reference=raw[:2],signature=sha(__file__))
                if i%100==0 or i+1==len(stems):
                    print(pool,i+1,round(time.monotonic()-start,2),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in "source bank local geo images package out".split():
        p.add_argument(name,type=Path)
    p.add_argument("--limit",type=int)
    main(p.parse_args())
