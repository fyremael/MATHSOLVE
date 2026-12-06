# SCC-001: synchronized mixed-depth capacity

Status: author-derived exact propositions and finite regression, not independent adjudication, Lean certification or novelty assessment. Base 0963a831ce97acb24e0ec23d23d089460ffa0d54. Continues CONTEXTUAL_ACQUISITION_TRADEOFF.md and SELECTOR_ACQUISITION_TRANSPORT.md. Split Boolean inputs x,y; free affine operations, charged AND, arbitrary reuse. We establish explicit exponential mixed-size demand at fixed mixed depth, with matching exponential scale. No unrestricted superpolynomial lower bound.

## 1. A depth-sensitive rank law

Use the semantic classification of the preceding work: a gate is local if its truth function depends on only one input group; otherwise it is mixed. Constants are local. Grant all local functions for free. In an actual history, collect the local terms of each mixed operand into one function of x and one of y, plus the fixed affine combination of earlier mixed gates. Treat those local functions as independent formal Boolean inputs. This produces an exact relaxed synchronized history of s mixed gates, even when local gates were computed using mixed intermediates. The mixed depth d is the largest length of a path following direct mixed-to-mixed operand dependencies in this representation. Zero coefficients give no edge; paths through local outputs are not counted. This is NOT necessarily the full original circuit depth.

For each side there are at most 2s local operand slots. Let a,b be the dimensions modulo constants of the spans of their actual functions on the respective sides. Both are <=2s; choose bases and express every local operand term affinely in the corresponding basis. The final output is A(x)+B(y)+H(u(x),v(y)), with H computed on the formal independent basis bits by the same s mixed products. At mixed depth h the formal degree of a gate is <=2^h, by induction on the two operands (affine combinations and Boolean multilinearization do not increase degree). Hence deg H<=2^d. The local maps can themselves have arbitrary degree on the original inputs.

Center the table at arbitrary x0,y0:
    C_F(x,y)=F(x,y)+F(x,y0)+F(x0,y)+F(x0,y0).
Local output terms cancel. Expand H in square-free formal monomials u_I v_J. A term contributes to C_F precisely its product (u_I(x)+u_I(x0))(v_J(y)+v_J(y0)); terms with empty I or J vanish. Let k=2^(d-1) for d>=1. Every surviving term has |I|+|J|<=2k. Partition them into those with |I|<=k and the rest, which have |J|<=k-1. Group all terms in the first class by I, and those in the second by J. Each group is one outer product, irrespective of reuse or coefficients. Therefore with B(a,k)=sum_(i=0)^min(a,k) binom(a,i),
    rank_2 C_F <= B(a,k)+B(b,k-1)-2.
Exchanging the two sides gives the symmetric bound with a,b swapped. In particular
    rank_2 C_F <= B(2s,k)+B(2s,k-1)-2.                (1)
For depth zero C_F=0. At depth one there is a sharper exact direct estimate rank C_F<=2s: each mixed gate is a product of two sums of local functions, and centering eliminates its pure terms leaving at most two outer products. This is attained on the sum of s products (x_(2i)+y_(2i-1))(x_(2i-1)+y_(2i)), after centering at zero with two independent raw variables per side per gate. Its centered table has rank 2s.

Equation (1) measures joint bidegree capacity, not independent cost of each term. It retains a dependence on the longest mixed chain; it does not hold at an arbitrarily chosen smaller depth. Since the formal extension is in the relaxed model, any lower bound on s at given d applies to the actual history. One cannot assume a shallow mixed depth for an unrestricted computation.

## 2. Explicit size-depth demand

For equality E_n(x,y)=[x=y], let N=2^n. Center at x0=y0=0. Removing the zero row and column leaves I+J on N-1 indices, where I is identity and J all ones. Its kernel consists exactly of the constant vector (N-1 is odd), so rank C_E=N-2. For n>=2 and d>=1,
    N-2 <= B(2s,k)+B(2s,k-1)-2,
    N <= B(2s,k)+B(2s,k-1).                         (2)
At d=1 the sharper bound gives s>=2^(n-1)-1.

For 1<=k<=n-1, (2) implies 2s>=n-1>=k, since each B(2s,k) is at most 2^(2s). At z=k/(2s)<=1, the binomial generating function yields B(2s,k)<=z^(-k)(1+z)^(2s)<=(2es/k)^k. Thus
    s >= (k/(2e))*2^((n-1)/k).                       (3)
Here e is the base of natural logarithms. Formula (2) is an exact integer bound; (3) is a convenient consequence. At fixed depth d the mixed gate requirement grows exponentially in n, even granting all local functions for free.

This charge is in the original model: each actual mixed gate contributes at most two new local operand slots per side. At fixed depth allowance d, if L is the least D with B(D,k)+B(D,k-1)>=N, the residual demand max(0,L-2s_j) decreases by at most two per actual mixed gate (zero per local gate) and vanishes at any completed depth-d equality history. Its independent demand is established by the explicit target's centered rank and the balanced bidegree inequality, not the size of its materialized residual bank. This is a depth-conditioned conservation law; allowing d to grow changes L.

## 3. Matching scale and sharp depth one

For 1<=k=2^(d-1)<=n, partition the n positions into k nonempty blocks of nearly equal sizes b_i. For each block, equality is the XOR of 2^b_i rank-one products of local point indicators. This uses at most sum_i 2^b_i mixed gates at depth one; combine the k block equalities by a balanced tree of k-1 mixed gates, adding d-1 depth. Every local point indicator is available for free in the relaxed model, or can be constructed from local affine bits using additional purely local ANDs in an actual circuit. Thus the mixed gate bound is
    s <= sum_i 2^b_i+k-1 < 2k*2^(n/k)+k.
For fixed d, (3) and this construction match the exponential scale, within a constant factor depending on neither n nor k in the range k<=n-1. No total gate upper bound ignoring local costs is asserted.

Section 4 gives an exact depth-one characterization for every table, yielding s=N/2-1 for equality. Applying that construction within each block halves the leading constant of the block upper bound to sum_i(2^(b_i-1)-1)+k-1 = sum_i 2^(b_i-1)-1. If b_i=1 its block equality is affine in local features and has depth zero; the resulting tree still has depth at most d. This construction permits arbitrary local preprocessing; it is not an unrestricted lower bound on equality.

## 4. Exact general depth-one characterization and loss transport

For ANY table F, let R=rank_2 C_F. A rank decomposition C_F=sum_(i=1)^R a_i(x)b_i(y) exists by elementary matrix elimination, using functions vanishing at the reference points (choose a column basis and expand each column; the zero reference column has all coefficients zero). Combine any two rank-one terms into one mixed product:
    (a_1(x)+b_2(y))(a_2(x)+b_1(y))
      = a_1(x)b_1(y)+a_2(x)b_2(y)+a_1(x)a_2(x)+b_1(y)b_2(y).
The last two terms are free local corrections. If R is odd, use one extra product for the last rank-one term. Restore the original reference row and column as local output functions. Conversely every depth-one product supplies at most two centered outer-product directions. Therefore
    C_mixed,depth<=1(F) = ceil(rank_2 C_F/2).
This is an exact structural characterization in the free local model, including rank zero. It applies to arbitrary rectangular tables, not just symmetric ones. All corrections are purely local; no cross-context product is hidden in them.

For a uniform error budget E in [0,1], define centered rigidity
    R_E(F)=min{rank_2 C_G : Pr_(x,y)[G(x,y)!=F(x,y)]<=E}.
The minimum is over truth tables, not circuits. At depth one the optimal mixed gate count with that error budget is exactly ceil(R_E(F)/2), by the preceding constructive characterization. At greater depth (1) holds with R_E(F) on the left. The fixed-depth demand now has an explicit matrix-theoretic formulation, but computing or lower-bounding R_E for explicit dense targets is not supplied by this theorem. We do not assume any unproved rigidity property.

For equality the class-sensitive approximation guarantee from CONTEXTUAL_ACQUISITION_TRADEOFF.md gives rank G>=ceil(M0^2/(M0+2H0)) when M0>0 diagonal ones are retained and H0 off-diagonal false positives occur. The difference G+C_G is a sum of one x-only and one y-only table, of rank at most two. Thus rank C_G>=max(0,ceil(M0^2/(M0+2H0))-2). If M0>=cN and H0<=CN for constants c>0,C>=0, the rank is Omega(N), so the fixed-depth exponential size-demand scale persists. This is NOT constant uniform error: the zero table approximates equality within 1/N. A positive uniform-error bound would require a different target with a proved rigidity demand.

## 5. Implication for a polynomial mixed-gate budget

Let n>=2 and suppose equality is computed with s<=n^A for fixed A>0, with d mixed depth. From (2), if k=2^(d-1)<n, then n-1<=k log2(2es/k)<=k log2(2e n^A). Thus k >= (n-1)/log2(2e n^A), and
    d >= 1 + log2((n-1)/log2(2e n^A)).
If k>=n, this weaker bound holds automatically. This forces mixed depth at least log2 n - log2 log2 n - O_A(1), even though local functions have been granted for free. The block construction realizes polynomial mixed cost at depth log2 n - log2 log2 n + O(1) for suitable choices of k (take the least power of two >= n/log2 n when n is sufficiently large). Hence the scale of the depth threshold is tight. This is not a claim that the ordinary circuit depth is only this large: the local preprocessing must also be implemented if ordinary depth is charged.

## 6. Exact finite evidence

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/mixed_depth_capacity_replay.py. Seeds 202612067 and 202612068. Checks 512 actual histories, 2,371 gates including 1,831 mixed gates, all depths zero through eight, 178 depth-one histories and 390 positive centered ranks. Reconstructs 1,360 arbitrary tables (exhaustive at most eight entries, otherwise seeded) at varied centering references using 2,482 actual rank-pair products, each with its exact centered rank. Checks 21 equality depth cases, 50 block constructions and 327,588 truth entries, plus 1,793 exact integer capacity comparisons for n up to 256. All pass, capture 04bd10371b7e4c00bb400eb19dc0fc49. Finite regression is not independent proof or attestation. The approximation characterization and class-sensitive robustness are deductive consequences, not empirical error guarantees.

## 7. Boundary and successor

We have a target-intrinsic structural obstruction for synchronized factorizations with bounded mixed depth, in the form of centered rank and balanced bidegree. Its per-gate acquisition charge is bounded, with independent explicit exponential demand at fixed depth. The depth-one model has an exact rigidity characterization under approximation. The depth allowance cannot be treated as fixed in an unrestricted circuit: equality itself has an n-1-gate ordinary construction of logarithmic depth. When d grows to order log n, the bound reduces to linear-scale size. The next objective is to replace the single depth ceiling by a capacity profile of actual mixed dependencies (and charge shared prefixes only once), or find explicit rigidity demand that survives a more general common-history budget. No claim of explicit unrestricted superpolynomial hardness, novelty, Lean certification, or independent adjudication.

Boundary: SYNCHRONIZED_BALANCED_BIDEGREE_CAPACITY__EXPLICIT_FIXED_MIXED_DEPTH_EXPONENTIAL_DEMAND__EXACT_DEPTH_ONE_RIGIDITY__MATCHING_SIZE_DEPTH_SCALE__UNRESTRICTED_HISTORY_DEMAND_OPEN.
