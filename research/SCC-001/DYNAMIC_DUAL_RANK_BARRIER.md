# SCC-001: dynamic dual rank and the terminal-collapse barrier

Status: author-derived exploratory propositions and finite exact regression; no independent adjudication, Lean certification or novelty claim. Continues CHARACTER_INCIDENCE_BARRIER.md (#1365) at protected base 556d5c54247af8feb0033dd8f450a63072ab0f7e. Reuses the candidate safe-reachability theorems in ISOLATED_WITNESS.md (#1344) and TWO_WITNESS_REACHABILITY.md (#1360); the conclusions below depend on those theorems. One Boolean decision output, unrestricted AND reuse, free affine operations. This is a no-go for a specified class of dynamic rank potentials, not all rank invariants.

## 1. Dynamic dual ranks

Let B=F2^(F2^n) be the truth-function algebra, V0 the affine input space and V any legal feature space reachable from V0 by successive additions V'=V+span(uv), u,v in V. Put W=V0^perp in the linear dual of B, and W_V=V^perp, a subspace of W. Fix a target f. If f is already affine the initial demand must be zero, so assume f notin V0. Put e(lambda)=lambda(f) on W and U=ker e. Then f belongs to V exactly when W_V is contained in U.

Consider any fixed linear map T:W -> Y into a finite-dimensional F2 space and any fixed scalar bilinear form beta:W x W -> F2, both permitted to depend arbitrarily on f and n, but not on the evolving feature space V. Define dynamic ranks
    R_T(V)=rank(T restricted to W_V),
    R_beta(V)=rank(beta restricted to W_V x W_V).
These ranks are nonnegative and nonincreasing as V expands. A legal nonredundant gate cuts W_V by one linear constraint, hence drops R_T by at most one and R_beta by at most two: choose a basis of W_V extending a basis of W_V', delete one domain column for T or one row and column for beta. A redundant gate changes nothing. This is an absolute one-gate ceiling, regardless of arbitrary reuse or the dimensions of the matrices.

The difficulty is completion: a useful potential must vanish on every reachable state V with f in V. We next characterize exactly when these dynamic ranks obey that condition.

## 2. Classification by terminal reachability

By the hyperplane reachability theorem in ISOLATED_WITNESS.md, every codimension-one feature subspace containing V0 is reachable. By TWO_WITNESS_REACHABILITY.md, the same holds for every codimension-two feature subspace containing V0. Their histories can be exponentially long; the uniform one-gate requirement of a conservation law ranges over them as well as short histories.

Claim: R_T vanishes on every reachable completed state iff T(U)=0. Necessity: each nonzero u in U gives the reachable completed hyperplane ker u, whose dual is span(u). Its rank must be zero. Sufficiency follows from W_V subset U at completion. Thus T factors through the one-dimensional quotient W/U; its initial rank is at most one. In fact a nonzero terminal T has rank one at every incomplete state.

Claim: R_beta vanishes on every reachable completed state iff beta restricted to U x U is zero. Necessity: given u,v in U, their span has dimension zero, one or two. In positive dimension its annihilator is a reachable completed feature space by the corresponding predecessor theorem. Rank zero there forces beta(u,v)=0. Sufficiency again follows from W_V subset U. Consequently choose lambda0 with e(lambda0)=1 and write W=span(lambda0) direct sum U. Then
    beta(a lambda0+u, b lambda0+v) = c ab + a L(v) + b R(u),
where c=beta(lambda0,lambda0), L=beta(lambda0,-)|U and R=beta(-,lambda0)|U. In a basis the matrix is [c L; R 0]. Its rank is at most two. It is two exactly when both L and R are nonzero, one when exactly one is nonzero or when both vanish and c=1, and zero otherwise. In particular arbitrary fixed target-dependent coefficients and exponentially large matrix representations do not give a superpolynomial initial rank under terminal extinction.

For an alternating form the description simplifies to beta=e wedge h for a linear functional h, so its rank is two exactly when e and h restrict independently to W_V. This includes the pair of marked evaluations at f and a second truth function, modulo affine inputs. No restriction to alternating or symmetric forms is required for the theorem.

## 3. Even exponentially large weighted sums collapse on one legal gate

Let Phi(V)=sum_i w_i R_i(V) be any finite nonnegative weighted sum of the above linear or bilinear ranks, with weights and maps fixed for the target but otherwise arbitrary, possibly exponentially many. Suppose Phi vanishes at every reachable completed state. Discard zero weights. Nonnegativity implies each remaining component vanishes there, so section 2 applies.

Theorem: there exists a reachable incomplete feature state H and one legal gate g with f in H+span(g) such that
    Phi(H)-Phi(H+span(g)) = Phi(H) >= Phi(V0)/2.
In particular if K(n,f) bounds the drop of Phi on EVERY legal gate between reachable feature states, Phi(V0)<=2K(n,f). No superpolynomial demand-to-capacity ratio is possible in this class, even for an arbitrarily complicated target-dependent family.

Proof: choose lambda0 with e(lambda0)=1, fix it, and choose mu uniformly in U (including zero). Let S_mu=span(lambda0,mu) and H_mu=S_mu^perp. This state contains V0, does not contain f, and has codimension one or two. By predecessor reachability it is reachable. If mu is nonzero, H_mu+span(f) is a containing hyperplane. The one-constraint reachability theorem applied FROM H_mu gives one legal product g in that hyperplane outside H_mu, because the difference of dimensions is one. If mu=0, H_mu is a hyperplane and a product outside H_mu must exist: otherwise H_mu is a unital point-separating subalgebra containing the coordinates and hence B, contradiction. In either case exactly one gate reaches H_mu+span(f), and Phi becomes zero.

For a terminal linear rank, every S_mu retains the entire initial rank (zero or one). For a terminal bilinear form of initial rank zero there is nothing to show. Its restriction on S_mu, when mu nonzero, has matrix [c L(mu); R(mu) 0]. If mu=0, interpret the rank as that of [c], or equivalently add a zero row and column. If both L and R vanish the full initial rank is retained. If exactly one is nonzero, its uniform bit is one with probability one half, giving rank at least one with that probability. If both are nonzero and equal, they are both one with probability one half, giving rank two. If both are independent, the four patterns 00,01,10,11 are equiprobable, and the latter three have ranks at least 1,1,2. Thus in every case E_mu R_i(H_mu)>=R_i(V0)/2. By linearity of expectation, E_mu Phi(H_mu)>=Phi(V0)/2; at least one mu realizes the bound. Its one terminal gate proves the claim. This works without independence between rank components. For dim U=0 the only possible component ranks are zero or one, and the same argument gives full retention.

The factor two is exact for the averaging step: for rank two with c=0 and L=R nonzero, the restricted rank is two on exactly half of U. No claim of a universally optimal factor for all legal gate histories is made. The final-gate witness may occur after a very long history, which is legitimate for a uniform all-history capacity theorem but does not establish a barrier to a horizon-restricted or amortized ceiling.

## 4. Nonlinear submodular aggregation also fails

For any finite family of individually terminal-zero ranks, let E consist of rank tokens (i,j), 1<=j<=R_i(V0). Put E(V)={(i,j):j<=R_i(V)}. Let F:2^E -> R_{>=0} be any monotone submodular function with F(empty)=0, fixed for the target. This allows coverage, weighted sums, capped rank sums, maxima of nonnegative token weights, and other diminishing-return aggregations; it is not a general arbitrary nonlinear function of ranks. Define Psi(V)=F(E(V)). It is monotone under gates and terminal-zero.

Use the SAME random S_mu from section 3. Each initial token survives with probability at least 1/4. For a rank-one form this follows from the rank-one case above (probability at least 1/2); for rank two the event L(mu)=R(mu)=1 has probability at least 1/4, and on that event both tokens survive. Linear rank tokens always survive. Fix any ordering E={a_1,...,a_m}. Write delta_i=F({a_1,...,a_i})-F({a_1,...,a_(i-1)}), which is nonnegative. For any subset S of E, the submodular diminishing-return inequality implies
    F(S) >= sum_{i:a_i in S} delta_i:
expand F(S) in the induced ordering and compare each marginal to the marginal conditioned on the full preceding prefix. Taking expectations yields
    E_mu Psi(H_mu) >= (1/4) sum_i delta_i = Psi(V0)/4.
Some reachable H_mu therefore loses at least a quarter of the initial potential on its single terminal gate. With any uniform gate ceiling K, Psi(V0)<=4K. No independence of token survival is assumed. This proof requires each component to be terminal-zero, not merely that some arbitrary nonmonotone aggregator vanish at completion.

## 5. Exact finite replay

Run python3 research/SCC-001/dynamic_dual_rank_replay.py. Exhaustively enumerates 66,066 binary bilinear forms on spaces of dimension one through four, checking the terminal classification by all one- and two-dimensional subspaces of the target-annihilating hyperplane. The 170 terminal forms satisfy the rank ceiling and expected retention; 284 token probability checks. Seed 291126: 264 linear maps, 264 weighted aggregates and 264 submodular coverage aggregates in dimensions one through eleven. Actual truth-table products reach all 51 nonzero dual line/plane states for two and three inputs and twelve seeded four-input states, using 223 safe gates; all 157 nonzero quotient classes at these 63 states admit an actual single terminal gate. Initial capture f3268bc378ce49cd92cb7d1d56204778. Author-side finite regression, not independent proof or attestation.

## 6. Consequence and actual boundary

Dynamic fixed linear and bilinear dual rank potentials have the desired monotonicity, a gate-local rank inequality, and arbitrary reuse. Yet terminal reachability reduces their individual initial ranks to at most one or two respectively. Even target-specific nonnegative weighted sums and monotone submodular aggregation of such rank tokens cannot create a superpolynomial ratio: reachable one-gate terminal completions force the uniform capacity to scale with the initial demand. This is stronger than counting individual ranks or noting that a particular easy target admits a cheap circuit. It applies to each fixed target, including unknown hard targets, and permits the weights and forms to depend on its complete truth table.

The argument does not apply to evolving matrices whose entries or defining pairings depend nontrivially on V, signed sums with cancellations, arbitrary nonlinear rank functions, terminal-zero differences of ranks of nonterminal components, higher-order tensors (codimension-three reachability already fails), or capacity inequalities restricted to bounded histories or suitably amortized rather than uniform. These are real exclusions from the hypotheses, not claims that those alternatives work. A viable successor must break the fixed-pairing restriction or the uniform all-history collapse. In particular an evolving relative rank defect with canonical transport under V->V+span(uv), or a horizon-dependent capacity that is proved along all histories up to the proposed budget, is not refuted here.

No explicit superpolynomial target demand, SAT separation, independent adjudication, Lean certification or novelty claim. The predecessor safe-reachability results are reused as author-derived lemmas, not as independently certified theorems.

Boundary: FIXED_DUAL_LINEAR_BILINEAR_RANK_CLASSIFIED__TERMINAL_COLLAPSE_WEIGHTED_AND_SUBMODULAR__EVOLVING_OR_HORIZON_RELATIVE_RANK_OPEN.
