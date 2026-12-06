# SCC-001: compositional certificates, exact interfaces and hidden acquisition

2026-12-06 UTC. Author-derived exploratory results and bounded exact regression, not independent adjudication, Lean certification or novelty assessment. Protected research base 0963a831ce97acb24e0ec23d23d089460ffa0d54. Continues SPECTRAL_COUNTING_BARRIER.md and CONTEXTUAL_ACQUISITION_TRADEOFF.md. Model: free affine operations, charged Boolean AND, arbitrary reuse, no deletion of available features. The semantic objects below are feature subspaces, not numerical spectral contractions. The aim is to certify parameterized families without expanding their entire gate histories.

## 1. Exact interfaces and resource contracts

Let B be the Boolean truth-function algebra on n bits, over F2. An interface V is a linear subspace containing the constant 1; the ambient initial state V0 also contains the raw input coordinates. An exact certificate V -> W asserts that a sequence of legal products, with operands in the current available space, extends V to exactly W. Each charged product is retained. A certificate is rank-tight if its charge equals dim W - dim V. This is an independently justified lower bound for attaining W, since a single charged gate adds at most one dimension. Every exact certificate can be normalized to rank-tight form by skipping each redundant product (one already available in the current state). This is a normal-form property, not a proof that every proposed W is exactly attainable. The given V may itself have a cost of acquisition, not included in this relative contract.

The following proof rules specify a small symbolic certificate language:
- ATOM: if u,v in V, extend to V+span(uv), with charge zero or one according to membership.
- SEQUENCE: V -> W -> X composes, adding charges.
- FRAME: if V -> W and V subset S, extend S to S+W; charge exactly dim(S+W)-dim S.
- PRODUCT BANK: if A,C are subspaces of S, let AC be the span of all products of members of A,C. Extend S to S+AC, charge dim(S+AC)-dim S.
- PARAMETERIZED FOLD: verify an initial interface and a uniform induction step, including its resource recurrence. The induction hypothesis is a theorem for every parameter value, not a sampled claim. An implementation may enumerate the certified gates when execution is requested; the proof need not enumerate them.
- HIDE: an exact certificate V -> W can advertise any output interface U with V subset U subset W and the same upper budget. The conclusion is availability of U, NOT that the actual final state is U or that its rank difference certifies the full charge. Keep W, or a sound description of it, as the private realization witness.

The first four rules are derived below; FOLD is ordinary induction over those rules. HIDE is a weakening of the semantic postcondition. This is not yet a formally implemented proof checker for arbitrary certificates. Background: compositional certified resource bounds and amortized/Hoare-style assertions (Carbonneaux, Hoffmann and Shao, https://flint.cs.yale.edu/certikos/publications/ccrb.html); vector-valued Boolean multiplicative complexity (Find and Boyar, https://arxiv.org/abs/1407.6169). We do not claim novelty for the elementary rank lower bound, tensor bases, or induction principle.

## 2. Frame theorem: exact cost with overlap

Suppose an exact certificate V -> W exists and S contains V. Replay the original product sequence in S, skipping products already available. At each point the replay space equals the sum of S and the original space at that point, by induction. In particular both operands are available and skipped gates do not affect this equality. At completion it is S+W. Every retained product adds one dimension, so the exact number of gates is

$$
c_S(W)=\dim(S+W)-\dim S
      =\dim W-\dim(S\cap W).
$$

This is optimal among ALL continuations from S that make W available, even those permitting extra intermediate features. No context independence of the operands' values is required. All overlap is subtracted automatically; even S need not be reachable from V0 for the relative result.

Thus two exact certificates from V with endpoints W1,W2 can be composed in either order, replaying the second in the first's final state. The endpoint is W1+W2 and the total charge is dim(W1+W2)-dim V, not the sum of their isolated charges. The saving is dim(W1 intersect W2)-dim V. For a finite family of contracts, the total charge telescopes to the rank of the entire join over V. Pairwise overlap subtraction alone is not generally sufficient; the next block must be framed by the full join already acquired. This is a semantic optimum for the specified joint bank, not a claim about the cost of computing only a selected member.

For PRODUCT BANK, choose finite bases of A and C, and consider every product of basis vectors. Bilinearity ensures they span AC. Since every factor is already available, greedily adding only independent products reaches S+AC exactly and attains the rank lower bound. No need to compute other auxiliary products. Thus the rule is valid even for arbitrary intersecting banks or an ambient space already containing some products. Computing the rank efficiently on a succinct arbitrary bank is NOT implied.

## 3. Exact safe saturation and the failure of ordinary meets

Fix V and a proposed W containing V. Define a monotone saturation inside W by W_0=V and

$$
W_{i+1}=W_i+\mathrm{span}\{uv:u,v\in W_i,\ uv\in W\}.
$$

Each round is legal: choose a basis of new directions from the safe products, and acquire them sequentially. The dimension grows strictly until fixed, in at most dim W - dim V strict rounds. At a fixed point P every legal safe product is already present. By induction over any other exact history inside W, all its intermediate spaces are contained in P. Consequently P is the greatest exactly reachable interface inside W; W is exactly attainable iff P=W.

This is an exact characterization of rank-tight endpoint attainability, not a polynomial-time procedure in a succinct description. It is monotone in W, idempotent and contractive. From a common V the attainable endpoints form a join-closed finite family. Their meet as attainable endpoints is the saturation of their ordinary intersection, not necessarily the intersection itself.

A sharp specimen on three bits a,b,c:
W1=V0+span(ab,abc), W2=V0+span(ac,abc). Both have two-gate exact certificates. Their ordinary intersection is U=V0+span(abc), because square-free Boolean monomials are independent. No product of two affine functions has a cubic coefficient. Thus no nonredundant first gate can stay inside U, and saturation inside U returns V0. Yet the one-output function abc is computable in two gates. The shared result is accessible through either private intermediate, but the intersection does not retain an exact certificate of its acquisition.

More generally let f_n=product_i x_i for n>=2 and U=V0+span(f_n). The advertised interface has rank increase one, whereas attaining f_n needs exactly n-1 gates: the obvious product chain attains the bound, and the relative-degree promotion theorem of RESULT.md reduces the degree of a fixed target by at most one per gate from initial degree n to at most one. Every nonredundant realization has at least n-2 acquired dimensions outside the advertised interface. This is not a failure of rank conservation. It is a failure of attempting to measure the charge from the public interface alone.

For any advertised U containing V, define its exact interface-completion defect as the least dim W - dim U over exactly attainable W containing U (the full Boolean algebra generated by V is available if U lies in it). The least cost of attaining U is dim U - dim V plus this defect: any history ends in an attainable W and costs at least its rank gap; any such W has a normalized certificate attaining it. This is an exact decomposition, but minimizing the defect is as hard as the underlying relative acquisition problem. It is not an independently computed lower-bound measure. The hidden-dimension example gives defect n-2.

## 4. Tensor certificates for parameterized families

Let the raw input be split into disjoint blocks X_i, and let A_i be independently available local unital feature banks on those blocks, each containing its raw coordinate functions. Set d_i=dim A_i and S=sum_i A_i, with the banks lifted to the common cube. This is a relative initial interface: acquiring the local banks may have its own cost. Choose local bases beginning with 1. Products of one basis function from each block are independent: the full function algebra on a Cartesian product is the tensor product of the individual truth-function algebras, and independent bases extend to bases of these finite vector spaces. The target joint tensor bank T therefore has dimension product_i d_i, whereas S has dimension 1+sum_i(d_i-1); independence of the nonconstant local directions follows by the same tensor basis.

The two-bank merge of already available tensor banks of dimensions a,b on disjoint sets of blocks needs exactly (a-1)(b-1) further gates in the context consisting of those banks and the still separate local banks. Enumerate products of their nonconstant basis functions. They are new independent tensor directions, with both factors already available. This proves the semantic and resource step once for ALL values of a,b. Recursively merge a partition of the blocks, by any binary tree, retaining the complete joint bank. All intermediate features are contained in T. The total exact charge telescopes to

$$
\boxed{c(S,T)=\prod_i d_i-1-\sum_i(d_i-1).}
$$

This holds for arbitrary local bank functions, not only monomials, and the count is independent of the merge tree. In a larger initial frame the cost is instead dim(S'+T)-dim S', by section 2. One cannot claim the disjoint-bank cost when previously acquired mixed features have already paid part of it.

For one bit per block, A_i=span(1,x_i), d_i=2. The certificate schema acquires the full Boolean function bank using exactly

$$
2^n-n-1
$$

AND gates. A uniform fold can also attach one coordinate at a time, taking every nonconstant basis function of the current tensor bank and multiplying by the new coordinate. A single induction step proves both semantic independence and the resource recurrence for all n. There is no need to list the 2^n basis elements or gates to verify this mathematical family theorem. The integer resource expression has O(n) binary digits when evaluated, and the schema has a fixed number of proof rules plus the parameter and indexed coordinate declarations. We do not claim a verifier polynomial in log n, a succinct proof for every arbitrary circuit, or an inexpensive algorithm to discover such certificates.

This is computational compression with independently justified compositionality: a concise certificate proves an exponential execution resource requirement for the specified materialized bank. It does NOT prove that computing a single indexed response needs exponential resources. For example equality on two n-bit blocks needs n-1 products by multiplying the n affine equality literals, while materializing every fixed-selector response in a common x-only available bank requires exactly 2^n-n-1 gates, since those point indicators span the entire truth algebra. This is the previously established materialization boundary, now equipped with a parameterized exact resource certificate.

## 5. Verification and next theorem

Run python3 research/SCC-001/compositional_certificate_replay.py. Pinned script 594c7f953b4fa480037574b8a33d98d335795139, SHA-256 4c009bfa6927b13536db06abef011c706e3d7147f7e3d9cf69d4141ae08a08a8. Local capture 4c358096cf904bb2933faaf9188a5179. Exact PASS: independently enumerate all 67 interfaces above the affine space on three bits, BFS finds 59 exactly attainable; 67 greatest safe saturation checks, 3,953 arbitrary frame executions, 3,481 join/internal-meet comparisons. Explicit ordinary-meet obstruction. 84 tensor families with 156 merges, full banks n=1..7 (up to 120 actual products), hidden-interface fixtures n=3..8. These are full finite truth-table computations, not proof by enumeration or independently attested verification.

The calculus has semantic contracts, exact contextual resource accounting for rank-tight interfaces, and induction-based certificate compression. Its fundamental remaining obligation is to force a target-conditioned interface (or a family of compatible continuation contracts) independently of the circuit. It is invalid to demand a large materialized bank merely because one decision function defines many indexed residuals or spectral consequences. The completion defect isolates hidden acquisition but is not a shortcut to its lower bound. The next task is to develop sufficient interface witnesses for single-output continuation constraints, including how much private state must remain accessible to compose them, then establish a target-derived demand exceeding rank of an arbitrarily chosen output bank. No unrestricted superpolynomial lower bound or SAT separation is claimed.

Boundary: EXACT_FRAME_AND_JOIN_RESOURCE_LAW__GREATEST_SAFE_SATURATION__MEET_AND_HIDING_OBSTRUCTION__PARAMETERIZED_TENSOR_CERTIFICATE__SINGLE_TARGET_INTERFACE_DEMAND_OPEN.
