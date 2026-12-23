"""Score frozen paired tag offers by strict worksheet matches."""
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from id_tagprefix_freeze import read,write,tag,here,budget

labels = ('nonmixed','missing','unbalanced','wrong','exact')


def score(tagfile,rolefile):
    rows = read(budget,'0aec2f8f5c7b7b51fdf5e13abf9de24d3fe4ef2f95f62b309ef083ad70abea36')
    audio = {(r['second'],r['channel']):r for r in tag(tagfile)}
    roles = {(r['second'],r['channel']):r for r in read(rolefile,
        '677f25c023bb83ae90bfeda2878cf82fc8650aa94e677f0ca1e021ef4c14a200') if r['method']=='gap'}
    for r in rows:
        key = r['second'],r['channel']
        data = audio[key]
        targets = list(map(int,data['targets'].split()))
        p = list(map(int,data['picks'].split()))
        j = int(r['rank4'])
        flags = []
        if key in roles:
            assert roles[key]['targets']==data['targets']
            flags = roles[key]['roles'].split()
        ties = missing = 0
        matches = []
        for i in [0,1,j-2,j-1]:
            d = [abs(p[i]-t) for t in targets]
            if min(d)>240:
                missing+=1
                matches.append(None)
            elif d.count(min(d))>1:
                ties+=1
                matches.append(None)
            else:
                matches.append(d.index(min(d)))
        valid = [i for i in matches if i is not None]
        assert len(set(valid))==len(valid)
        pair = ''.join(flags[i] if flags and i is not None else '?' for i in matches)
        if not flags:
            label = 'nonmixed'
        elif len(valid)<4:
            label = 'missing'
        elif pair.count('0')!=2:
            label = 'unbalanced'
        elif pair in ('0011','1100'):
            label = 'exact'
        else:
            label = 'wrong'
        yield dict(r,k=data['gap'],clip=data['clip'],unmatched=missing,ties=ties,
                   possible=int(min(flags.count('0'),flags.count('1'))>=2),pattern=pair,label=label)


def summary(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[r['channel'],r['omit'],r['method']].append(r)
    for (c,o,m),sub in groups.items():
        total = int(sub[0]['grid'])
        all_exact = sum(r['label']=='exact' for r in sub)
        for policy in ('all','top20'):
            shown = [r for r in sub if r['keep']=='1' or policy=='all']
            assert len(shown)>=20
            counts = {k:sum(r['label']==k for r in shown) for k in labels}
            yield dict(channel=c,omit=o,method=m,policy=policy,grid=total,eligible=len(sub),
                       shown=len(shown),refused=total-len(shown),possible=sum(r['possible'] for r in shown),
                       unmatched=sum(r['unmatched'] for r in shown),ties=sum(r['ties'] for r in shown),
                       **counts,balanced=counts['exact']+counts['wrong'],
                       unsupported=len(shown)-counts['exact'],missed_exact=all_exact-counts['exact'],
                       expected=all_exact*len(shown)/len(sub))


if __name__=='__main__':
    rows = list(score(*map(Path,sys.argv[1:])))
    write(here/'id-tagprefix-decisions.csv',rows)
    write(here/'id-tagprefix-summary.csv',list(summary(rows)))
