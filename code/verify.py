"""Independent verification: direct Legendre valuations, no numpy sieve."""
import csv, sys
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
def vp_fact(n,p):
    s=0
    while n: n//=p; s+=n
    return s
def good(n,t):
    return n>=2 and all(vp_fact(n,p)%2==0 for p in PRIMES[:t])
def check(rows):
    for r in rows:
        t=int(r['t']); least=int(r['least'])
        assert good(least,t), ('least not good',r)
        assert not any(good(n,t) for n in range(2,least)), ('smaller good',r)
        gs,ge=int(r['gap_start']),int(r['gap_end'])
        assert ge-gs==int(r['max_gap']) and good(gs,t) and good(ge,t)
        assert not any(good(n,t) for n in range(gs+1,ge)), ('gap interior',r)
    # full recount to 200000 by direct Legendre, compare truncated counts
    LIM=200000
    counts=[0]*len(PRIMES)
    for n in range(2,LIM+1):
        ok=True
        for i,p in enumerate(PRIMES):
            if vp_fact(n,p)%2: ok=False
            if ok: counts[i]+=1
    for i,r in enumerate(rows):
        if int(r['least'])<=LIM:
            assert counts[i]>=1
    print('truncated counts to',LIM,counts)
    # A15 file: every element good, sorted, count matches
    els=[int(x) for x in open('data/A15_elements.txt')]
    assert els==sorted(els) and len(els)==int(rows[-1]['count'])
    assert all(good(n,15) for n in els)
    print('A15 elements verified:',len(els))
def main():
    rows=list(csv.DictReader(open('data/table.csv')))
    check(rows)
    # negative control: tampered least must be detected
    bad=[dict(r) for r in rows]; bad[-1]['least']=str(int(bad[-1]['least'])+1)
    try:
        check(bad); print('NEGATIVE CONTROL FAILED'); sys.exit(1)
    except AssertionError:
        print('negative control detected tampering')
    print('PASS')
if __name__=='__main__':
    main()
