# One increment and two lexicographic orders

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A225900](https://oeis.org/A225900) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　高々1か所に1を足して行・列を辞書順にできる二値行列を数える。任意の幅 $k$ で多項式の次数 $2^k$ と最高次係数を決定し、幅6までは全ての正の高さで成立することを証明。

Let $T(n,k)$ count binary matrices of height $n$ and width $k$ whose rows and columns can both be made lexicographically nondecreasing by adding one to at most one entry. Addition is ordinary, so changing a 1 into a 2 is allowed. We count the original matrices, regardless of how many repairs work.

[OEIS A225900](https://oeis.org/A225900), R. H. Hardin, 20 May 2013, gives an empirical degree for the first six widths.

## Theorem

Put $N=2^k$. For every $k\ge1$, the count is a polynomial in $n$ for $n\ge N+1$, of degree $N$ and leading coefficient

$$
\frac{k2^{k-1}}{N!}.
$$

For each $1\le k\le6$ that same polynomial applies for **all** positive heights. The general bound here is sufficient and makes no claim of sharpness.

## Proof

There are $N$ possible original binary rows, ordered as words. First consider matrices with a row descent. Increasing a row cannot fix a descent immediately following it, so a repair must be in the row immediately after the descent. There can only be one descent. Write the matrix uniquely as a nonempty prefix, the exceptional row $a$, and a possibly empty suffix. Delete $a$. All ordinary rows remaining must be sorted.

Fix $a$ and the sets of different rows in the prefix and suffix separately. In each part the rows must occur in ascending runs, one run per distinct word. The descent condition and existence of a repair are independent of the positive lengths of these runs. In fact the row constraints only test the two neighbours of $a$, and repeating an ordinary row does not affect any lexicographic column comparison. If $r$ is the total number of ordinary runs, each feasible choice therefore contributes

$$
\binom{n-2}{r-1}\quad(n\ge2).
$$

The two sets can intersect in at most one word, namely the common boundary row. Thus $r\le N+1$. Equality requires all words to occur, with one word $t$ repeated across the boundary. The corrected row must equal $t$, so $a$ is obtained by changing one of the ones of $t$ to zero. Every such choice works. In the full ascending list of all binary words each adjacent column pair first differs with 0 on the left and 1 on the right. Duplicating $t$ preserves this. The original row $a$ is strictly less than $t$, so the descent is genuine. These cases contribute exactly $k2^{k-1}$ terms of degree $N$, one per choice of a word and a marked one in it.

Now suppose the original rows are sorted. Fix the set of words present and, for each run, whether its length is one or at least two. Only the last row of a run can be increased while keeping the rows sorted. For a candidate repair, every run except the chosen one can be collapsed to one row, and the chosen run has either zero or at least one unchanged copies before the repair. Thus repairability depends only on the fixed data. With $s$ runs of which $h$ are long, each feasible choice contributes $\binom{n-s-1}{h-1}$ for $n\ge N+1$ if $h\ge1$, by distributing the lengths beyond the mandatory first copies. If $h=0$ the contribution is then zero. The degree is at most $N-1$. This proves the all-width assertion.

## Certificate for the six positive-height claims

Compute $T(n,k)$ exactly for $0\le n\le2N+1$, setting the empty count to one. The following deterministic state construction counts each input once.

After reading an input prefix, retain the set of all feasible triples $(u,S,b)$. Here $u$ is the last corrected row, $S$ is the set of adjacent column pairs already strictly increasing in the prefix, and $b$ records whether the increment has been used. Start with an empty last row and no marked pairs. On reading $w$, try $w$ unchanged and, when permitted, each single increment of $w$. Require the resulting row to be at least $u$. A descent in that row is permitted only at a marked column pair. Mark its ascents. Take the union of destinations for this one input and discard empty sets. Each nonempty state accepts. The column test implements the first unequal entry rule, giving precisely the claimed count.

Let $d=N+1$. The verifier computes

$$
c_m=\sum_{j=0}^d(-1)^j\binom{d}{j}T(m-j,k)
$$

for $d+1\le m\le 2N+1$. Every value is zero. The polynomial already proved for $n\ge N+1$ has vanishing differences of order $d$. Starting at $m=2N+1$ and descending determines one earlier term per identity, through height one, because the coefficient of $T(m-d,k)$ is a unit. This proves all six claims.

| Width | Reachable states | Labeled transitions | Last height checked |
|---:|---:|---:|---:|
| 1 | 5 | 9 | 5 |
| 2 | 19 | 54 | 9 |
| 3 | 76 | 353 | 17 |
| 4 | 316 | 2,603 | 33 |
| 5 | 1,340 | 20,866 | 65 |
| 6 | 5,736 | 174,597 | 129 |

Run `python3 -I -B verify.py`. In particular $T(3,3)=145$, while allowing only zero-to-one changes gives 143.

## Prior work and scope

See also [A225894](https://oeis.org/A225894) for width two. A search on 10 December 2026 by table number and lexicographic repair condition, including indexed web records and the issues and pull requests of [Left to Solve](https://github.com/lefttosolve2/open-math-agents), found no prior proof of this general result. This is a search limitation, not a priority claim.
