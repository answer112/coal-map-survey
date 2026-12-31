"""Recount the screening and geographic sensitivity results from published records.
Run python -B coal-check.py --online or python -B coal-check.py --folder PATH
Only three pinned data archives are read. No model, image, label or package is needed.
The program does not execute downloaded code, write files or perform model inference.
"""
import argparse, io, urllib.request
from pathlib import Path
import zipfile,json,hashlib

ARCHIVES = {
    'coal-screening': ('86a6eab11ae7011b720b6bb0672e982c445ef302', 280978, '3bed3f4966a8ff1e236c4e657105e50e931206ff8d6c25f815d39ac06c239020'),
    'coal-limits': ('19e5211249f16b32a0d463a8a14fd52534d408cd', 138914, 'df43ea5e19b5052611b7be856ff2dff43495fa78abe646bee055a1c5aa4bc34c'),
    'coal-direct': ('92dcf78ce06f8599e627e599f500bec01c9a0aec', 284383, '4f0d1c8df05e41db0ef24125fb374b0486b947a7a121656bef4aae61eb16beac'),
}

def verified(name,folder):
    rev, length, digest = ARCHIVES[name]
    filename = name + '.zip'
    if folder is None:
        url = 'https://raw.githubusercontent.com/answer112/coal-map-survey/' + rev + '/' + filename
        with urllib.request.urlopen(url, timeout=25) as f:
            data = f.read(length+1)
    else:
        data = (folder/filename).read_bytes()
    if len(data) != length or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Unexpected archive contents for ' + filename)
    print('Verified', filename)
    return io.BytesIO(data)

if not __debug__:raise ValueError("Use Python without -O")
def read(z,n):
    with zipfile.ZipFile(z) as pack:return json.loads(pack.read(n+'.json'))
def key(a):return (str(a['stem']),int(a['peak']))
def report(pool,src,nt):
    groups={key(x):int(x['group']) for x in pool}
    assert len(groups)==len(pool)
    matches={key(x) for x in pool if x['matched']}
    for x in src:
        assert groups[key(x)]==int(x['group'])
        assert x['matched']==(key(x) in matches)
    accepted=[x for x in src if x['strict'] and x['length']>=64]
    def drop(g):
        a=[x for x in accepted if groups[key(x)]!=g]
        assert len(set((key(x),x.get('pair',0)) for x in a))==len(a)
        n=sum(groups[k]!=g for k in matches)
        peaks=len(set(key(x) for x in a))
        return dict(matched=n,comparisons=n*nt,final=len(a),peaks=peaks,tiles=len(set(key(x)[0] for x in a)),
            per_comparison=len(a)/(n*nt),per_peak=peaks/n)
    rows={str(g):drop(g) for g in sorted(set(groups.values()))}
    base=drop(None)
    print('   all',base)
    print('   delete one group, ranges',[(k,min(x[k] for x in rows.values()),max(x[k] for x in rows.values())) for k in ('final','per_comparison','per_peak')])
    return dict(overall=base,omitted=rows)
def main(root,scr,lim):
    sizes=read(root,'size74')
    results={}
    for pool in ('main','held'):
        raw=read(scr,'screen_'+pool)['records']
        print(pool,'C/D. Ordered by initial visual score. Each row prints queue, filtered, Strict, Final, first 10/25/common Final.')
        limit=59 if pool=='main' else 31
        for name in ('list','overlay','region','D'):
            rows=[r for r in raw if r['method']==name]
            filtered=sorted((r for r in rows if r['supported']>=64),key=lambda r:(-r['score'],int(r['stem']),r['peak']))
            counts=[len(rows),len(filtered),sum(r['strict'] for r in rows),sum(r['strict'] for r in filtered)]
            print('  ',name,*counts,*(sum(r['strict'] for r in filtered[:k]) for k in (10,25,limit)))
        assert counts==([143,127,34,29] if pool=='main' else [64,58,10,10])
        results[pool]=report(sizes[pool]['records'],[dict(x,length=x['supported']) for x in rows],1)
        audit=read(root,'abstain74' if pool=='main' else 'held74')
        print('  Method, direct, matched supported, complete tiles, abstentions, Q, filtered, Strict, Final, Final at 10/25/common')
        for m in audit['method_order']:
            v=audit['compliance'][m]
            for cutoff in [16,64]:
                q=[r for r in audit['records'] if r['method']==m and r['area']>=cutoff]
                kept=sorted([r for r in q if r['supported']>=cutoff],key=lambda r:(-r['score'],int(r['stem']),r['peak']))
                src=audit['thresholds'][str(cutoff)]
                assert len(kept)==src['screen'][m]['u']
                counts=[]
                for budget in (10,25,src['minimum'],len(kept)):
                    fk={str(r['stem'])+'/'+str(r['peak']) for r in kept[:budget] if r['strict']}
                    other=src['budgets']['all' if budget==len(kept) else str(budget)][m]
                    assert fk==set(other['common'])|set(other['method_only'])
                    counts.append(len(fk))
            print('   ',m,v['direct'],v['matched_supported'],v['tiles/complete'],v['abstained'],len(q),len(kept),sum(r['strict'] for r in q),counts[-1],*counts[:3])
        print('  threshold, eligible, filtered, Final, inside/crossing/outside, patches mostly in three-pixel band')
        for cutoff in (16,64):
            q=sizes[pool]['summary'][str(cutoff)]['all']
            print('  ',cutoff,*(q[x] for x in ('E','filtered','final','inside','cross','outside')),q['bands']['3']['majority'])
    english=read(scr,'english72')['records']
    for name,which in [('wording',[1,2,3,4]),('scope',[5,6])]:
        print(name)
        results[name]=report(sizes['main']['records'],[dict(x,length=x['supported_area']) for x in english if x['method']=='pair' and x['pair'] in which],len(which))
    bi=read(scr,'bilingual72')['records']
    print('B1 to B6')
    results['bilingual']=report(sizes['main']['records'],[dict(x,length=x['u']) for x in bi if x['method']=='pair'],6)
    limits=read(lim,'reach73')['tests']
    scales=read(scr,'scale72')['scales']
    print('Eligibility, unique, window, candidate, reference, passed by Pair')
    for name,z in limits.items():
        if name.startswith('B'):
            passed={str(t['stem'])+'/'+str(t['peak']) for t in bi if t['method']=='pair' and t['pair']==int(name[1:]) and t['strict'] and t['u']>=64}
        else:
            passed={str(t['stem'])+'/'+str(t['peak']) for t in scales[name]['queues']['pair'] if t['strict'] and t['supported']>=64}
        check={r[0] for r in z['rows'] if any(local and n>=64 and box and mask for local,_,n,box,mask in r[-1])}
        assert passed==check and len(passed)==z['checks']
        print(name,*(z[k] for k in ('eligible','unique','reachable','local','checks')),len(passed))
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--online',action='store_true',help='Read three pinned archives from GitHub')
    group.add_argument('--folder',type=Path,help='Local directory with the three ZIP files')
    opts=parser.parse_args()
    data={n:verified(n,opts.folder) for n in ARCHIVES}
    results=main(data['coal-direct'], data['coal-screening'], data['coal-limits'])
    assert results == read(data['coal-direct'],'quick74')
    print('Checks passed. Results match quick74.json.')

