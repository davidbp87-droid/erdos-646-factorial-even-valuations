# Erdős problem #646 — even factorial valuations: least n, counts, gaps

**Finite partial result only.** #646 is already answered yes
(below); this package claims no infinitude result and is not
prize-eligible. It tabulates exact finite data up to 5,000,000.
Selected 2026-12-26: no pre-existing `publish-646/` and zero
mentions of 646 in `RESEARCH.md` (grep).

## Problem and prior work (declared)

#646: given distinct primes p1..pt, are there infinitely many n
such that n! is divisible by an even power of each pi (v_pi(n!)
even)? Berend (1997) proved yes, with bounded gaps (bound depending
on the primes); Hajdu–Papp studied densities/congruence extensions.
December 2026 records located: a qed.bot formalization task
(Aristotle, Feb 2026, proof to formalize: Berend 1997) and
FormalConjectures marking 646 research-solved. Correction
(2026-12-27, after the Erdős Problem a Day review gtpfsr): the
least-n column below is OEIS A240620, whose b-file (downloaded and
checked term by term on 2026-12-27) runs to t=46, well beyond
t=15; the least values are therefore known, not new, and this
package stands as a confirmation for that column. The original
2026-12-26 searches missed A240620. No priority/novelty claim,
not untouched.

## Result

For S_t = first t primes, A_t = {n>=2 : v_p(n!) even for all p in
S_t}. `data/table.csv` gives, for t=1..15 (p_t<=47), the least
element of A_t, |A_t cap [2,5,000,000]|, and the largest gap
between consecutive elements up to 5,000,000 with its endpoints.
Headline values: least elements 6,6,10,20,48,54,338,816,816,816,
816,816,37514,37514,37514 for t=1..15; |A_15 cap [2,5e6]|=186
(full list `data/A15_elements.txt`), largest A_15 gap up to 5e6 is
242540 (3532855 to 3775395). Counts are close to 5e6/2^t, as the
density results suggest; no density is proved here.

## Method

`code/compute.py` (numpy, nice -n 10): Legendre parity
v_p(n!) mod 2 = sum_k floor(n/p^k) mod 2, vectorised over
n<=5,000,000, intersected over the first 15 primes.

## Verification (adversarial, second implementation)

`code/verify.py` (log `logs/run.log`, PASS): direct Legendre
valuations in pure Python check every reported least element (and
that no smaller n>=2 works), both endpoints and the empty interior
of every reported maximal gap, all 186 listed A_15 elements, a full
direct recount up to 200,000, and detection of a tampered least
element (negative control).

## Reproduce

    ./run.sh

Repository: https://github.com/davidbp87-droid/erdos-646-factorial-even-valuations

## Disclosure

Author / submitter: David Balsa <davidbp87@gmail.com>. Publication
consent: yes. Produced with AI assistance, Muse (Meta) Spark 1.3.
David Balsa authorized this work and did not personally check the
mathematics. Not peer reviewed.
