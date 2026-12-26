"""Offline replay of fixed-map survey comparisons. Requires Python 3.10+ and NumPy."""
import csv
import hashlib
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'rebuilt'
OUT.mkdir(exist_ok=True)
source = ROOT / 'core.npz'
if not source.is_file():
    source = ROOT / 'inputs' / 'core.npz'
assert hashlib.sha256(source.read_bytes()).hexdigest() == '729d0805f9ef9b5f5c4811c689d05d4ae783a3f1967fec400ccd208e4440dcfd'
with np.load(source, allow_pickle=False) as z:
    data = {k: z[k] for k in z.files}
ids, countries = data['ids'], data['country']
original, shared = data['original'], data['shared']
added = ~original
assert (original.sum(), shared.sum(), added.sum()) == (62, 58, 76)
assert not np.any(shared & added)
groups = {'Original': original, 'Shared': shared, 'Added': added}
labels = ROOT / 'groups.csv'
if labels.is_file():
    with labels.open(encoding='utf8') as file:
        entries = {row['id']: row for row in csv.DictReader(file)}
    assert set(entries) == set(ids[added])
    for label in next(iter(entries.values())):
        if label != 'id':
            groups[label] = np.array([bool(int(entries[i][label])) if i in entries else False for i in ids])
            if label.startswith('cloud_'):
                groups['exclude_'+label] = added & ~groups[label]

def save(name, rows):
    with (OUT / (name + '.csv')).open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def partitions(side):
    n = side**2
    tiles = [np.arange(n).reshape(side, side)]
    xy = np.indices((side, side)).reshape(2, n).T - (side - 1) / 2
    while len(tiles) <= 3*n//8:
        k = len(tiles)
        children = [b for p in tiles for b in np.split(p, 2, axis=np.argmax(p.shape))]
        if k >= n//16:
            cells = np.stack([p.ravel() for p in tiles])
            halves = np.stack([p.ravel() for p in children])
            center = np.argsort(np.square(xy[cells].mean(1)).sum(-1), kind='stable')
            yield cells, halves, center, min(k, 3*n//8 + 1 - k)
        tiles = children

def evaluate(y, m, tree):
    # Each entry is an exact design variance. The last two columns move
    # the order and adjustment separately. Rows of m are fit by direction.
    original_map = np.repeat(m[:3], 4, axis=0)
    original_map = np.vstack((m[:3], original_map, original_map))
    def energy(cells):
        def deviations(a):
            z = a[..., cells]
            return z - z.mean(-1, keepdims=True)
        u, v, v0 = deviations(y), deviations(m), deviations(original_map)
        d = np.broadcast_to(np.sum(u*u, -1), v.shape[:-1])
        return cells.shape[-1] * np.stack((d, np.sum(v*v,-1), 2*np.sum(u*v,-1),
                                           np.sum((u-v)**2,-1), np.sum((u-v0)**2,-1)), -1)
    parts = []
    for p, h, center, length in tree:
        before = energy(p)
        gain = before - energy(h).reshape(len(m), len(p), 2, 5).sum(2)
        image = np.argsort(-m[:,p].sum(-1), axis=1, kind='stable')
        unshifted = np.argsort(-original_map[:,p].sum(-1), axis=1, kind='stable')
        def curve(order):
            rank = np.broadcast_to(order, image.shape)[:, :length-1, None]
            x = np.take_along_axis(gain, rank, axis=1).cumsum(1)
            return before.sum(1, keepdims=True) - np.pad(x, ((0,0),(1,0),(0,0)))
        a, c, f = curve(image), curve(center), curve(unshifted)
        parts.append(np.concatenate((a, c[:,:,[0,3]], f[:,:,[3]]), axis=-1))
    z = np.concatenate(parts, axis=1) * (1e6 / y.size**2)
    np.testing.assert_allclose(z[:,:,0]+z[:,:,1]-z[:,:,2], z[:,:,3], atol=1e-8, rtol=0)
    return z

def positions(side):
    r,c = np.indices((side,side))
    # Use the nearest edge to extend the source. Displacements are in native blocks.
    return np.array([((r-k*i).clip(0,side-1)*side + (c-k*j).clip(0,side-1)).ravel()
                     for k in (1,2) for i,j in [(-1,0),(1,0),(0,-1),(0,1)]])

def change(a,b):
    return 100*(a/b-1) if b>1e-10 else ''

def policy(mom):
    return float(np.clip(mom[2]/(2*mom[1]), 0, 1)) if mom[1]>0 else 0.

def values(mom):
    d,m,t,f,order_only,cd,cf,adjust_only = mom
    return dict(Center=cd, CenterFull=cf, D=d, M=m, twoC=t, H=d+m/4-t/2, F=f,
                V10=order_only, V01=adjust_only)

def main():
    plans_out, budgets, windows, directions, crosses = [], [], [], [], []
    for n in (256,1024):
        side = int(np.sqrt(n))
        tree, loc = list(partitions(side)), positions(side)
        b = np.arange(n//16,3*n//8+1)
        plans = {'Uniform': b>0, 'Six': b%(n//16)==0, 'Early': b==n//8,
                 'Single': b==3*n//16, 'Middle': b==7*n//32, 'Narrow': (b>=n//8)&(b<=5*n//16)}
        pred = data['pred'+str(n)].astype(float)
        for ref in ('maus','tang'):
            target = data[ref]
            if n==256:
                target = target.reshape(len(ids),16,2,16,2).mean((2,4))
            target = target.reshape(len(ids),n)
            tag = dict(n=n,ref=ref)
            profiles = []
            for idx,uid in enumerate(ids):
                base = pred[:,idx]
                moved = base[:,loc].reshape(3,2,4,n).transpose(1,0,2,3).reshape(24,n)
                z = evaluate(target[idx],np.vstack([base,moved]),tree)
                profiles.append(np.stack([z[:3].mean(0),z[3:15].mean(0),z[15:].mean(0)]))
                if added[idx]:
                    for plan, mask in plans.items():
                        q = z[3:15,mask].mean(1)
                        for j,row in enumerate(q):
                            directions.append(dict(**tag, id=uid, fit=data['seeds'][j//4],
                                                   direction='NSWE'[j%4], plan=plan, **values(row)))
            profiles = np.array(profiles)
            by_plan = {plan:profiles[:,:,mask].mean(2) for plan,mask in plans.items()}
            single_beta = policy(by_plan['Single'][shared,0].mean(0))
            for plan, z in by_plan.items():
                for k in range(3):
                    for i,u in enumerate(ids):
                        windows.append(dict(**tag,plan=plan,blocks=k,id=u,country=countries[i],
                                            original=int(original[i]),shared=int(shared[i]),
                                            recorded=int(target[i].sum()>0),**values(z[i,k])))
            for group, sel in groups.items():
                _, index, counts = np.unique(countries[sel],return_inverse=True,return_counts=True)
                for wt,w in [('W',np.ones(sel.sum())),('K',1/counts[index])]:
                    a = np.average(profiles[sel],weights=w,axis=0)
                    for k in range(3):
                        header = dict(**tag,group=group,weight=wt,blocks=k)
                        if group in ('Original','Added'):
                            for count,row in zip(b,a[k]):
                                budgets.append(dict(**header,reads=count,**values(row)))
                        for plan, mask in plans.items():
                            x = a[k,mask].mean(0)
                            v = values(x)
                            d,m,t,f,v10,cd,cf,v01 = x
                            h = v['H']
                            v00 = a[0,mask,3].mean()
                            plans_out.append(dict(**header,plan=plan,windows=int(sel.sum()),**v,
                                V00=v00,interaction=f-v01-v10+v00,shift_cost=change(f,v00),
                                order=change(d,cd),step_full=change(f,d),step_half=change(h,d),
                                net_full=change(f,cd),net_half=change(h,cd),rank_full=change(f,cf)))
                            if group=='Added' and wt=='W':
                                for method,beta in [('Half',.5),('Single',single_beta),
                                          ('Matched',policy(by_plan[plan][shared,0].mean(0))),
                                          ('ShiftMatched',policy(by_plan[plan][shared,k].mean(0))),
                                          ('Oracle',policy(x))]:
                                    adj = d+beta*(beta*m-t)
                                    crosses.append(dict(**header,plan=plan,method=method,
                                                        beta=beta,variance=adj,vs_half=change(adj,h)))
                        if group=='Added' and k==1 and ref=='maus' and wt=='W':
                            ratio = a[k,:,2]/a[k,:,1]
                            print(n, 'one block, strict interval',max(0.,max(ratio)-1),min(1.,min(ratio)))
            print(n,ref,'Shared Single coefficient',single_beta)
    for name,rows in [('schedules',plans_out),('budgets',budgets),('windows',windows),
                      ('pairs',directions),('coefficients',crosses)]:
        save(name, rows)
    def one(n,group,blocks,plan):
        x, = (r for r in plans_out if r['n']==n and r['ref']=='maus' and r['group']==group
              and r['weight']=='W' and r['plan']==plan and r['blocks']==blocks)
        return x
    for n,val in ((256,-11.41),(1024,-16.74)):
        assert round(one(n,'Original',0,'Uniform')['rank_full'],2)==val
    for plan, val in [('Single',5.26),('Uniform',-3.50),('Narrow',2.14)]:
        assert round(one(1024,'Added',1,plan)['step_full'],2)==val
    row = one(1024,'Added',1,'Single')
    assert round(row['net_full'],2)==-22.29 and round(row['net_half'],2)==-30.09
    print('Core comparisons verified. Output directory',OUT)

if __name__=='__main__':
    main()
