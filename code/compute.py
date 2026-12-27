"""Erdos #646 finite table: n<=X with v_p(n!) even for first t primes."""
import csv, os
import numpy as np
X = 5_000_000
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
def main():
    n = np.arange(X+1, dtype=np.int64)
    good = np.ones(X+1, dtype=bool); good[:2] = False
    rows = []
    for t, p in enumerate(PRIMES, 1):
        par = np.zeros(X+1, dtype=bool); q = p
        while q <= X:
            par ^= ((n//q) & 1).astype(bool)   # Legendre sum mod 2
            if q > X//p: break
            q *= p
        good &= ~par
        idx = np.flatnonzero(good)
        gaps = np.diff(idx); gi = int(np.argmax(gaps))
        rows.append(dict(t=t, p_t=p, least=int(idx[0]), count=int(len(idx)),
                         max_gap=int(gaps[gi]), gap_start=int(idx[gi]),
                         gap_end=int(idx[gi+1])))
        print(rows[-1], flush=True)
        if t == len(PRIMES):
            os.makedirs('data', exist_ok=True)
            np.savetxt('data/A15_elements.txt', idx, fmt='%d')
    os.makedirs('data', exist_ok=True)
    with open('data/table.csv','w',newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"X={X} done")
if __name__ == '__main__':
    main()
