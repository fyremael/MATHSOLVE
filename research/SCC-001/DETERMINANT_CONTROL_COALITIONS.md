# SCC M3: compatible control coalitions and filtered hidden cancellation capacity

Exploratory author-derived theorem and bounded exact regression, not independent adjudication, formal certification or novelty assessment. Protected base c48fc8b3e3905d36031437e5376f254a5a1abe9a. Continues DETERMINANT_COLLECTIVE_CANCELLATION.md, DETERMINANT_JOINT_DEMAND.md and canonical fixed determinant benchmark. Free affine operations, charged Boolean AND, arbitrary reuse. The theorem constrains multiple actual multipliers jointly without summing their individual hidden ranks. The exact determinant row-expansion witness exposes a sharp boundary. No improved unconditional determinant gate bound.

## 1. Filtered common quotient

Let B be the Boolean function algebra on m-by-m matrix entries over F2; M its linear span of all square minors including 1 (the rank-one-affine functions of #1523). Let P be the Boolean polynomial space of degree <k, 2<=k<=m. For ANY available function space V containing affine functions define

$$
E=V/(V\cap P),\quad T=(V\cap(M+P))/(V\cap P),
\quad H=E/T.
$$

Put D_k=dim E and h_k=dim H. The natural projection E->H measures acquired nonminor directions at this cutoff, not individual failed rank-one tests. All comparisons use the same quotient. If V contains det and k=m then dim T=1 and D_m=h_m+1, because the only order-m minor is determinant. This remains true even with gate outputs of degree >m. At other cutoffs T can have higher dimension; it is not legitimate to impose its materialization.

Use the established leading-symbol injectivity theorem of DETERMINANT_COLLECTIVE_CANCELLATION.md, section 3: for a Boolean f of degree d with nonzero leading symbol in the order-d minor span and nonzero p of degree <d, deg(fp)=d+deg p. This follows from the predecessor exterior multiplication proof and applies to arbitrary lower-degree coefficients. Consequently if a nonzero class in T has representative v of degree d>=k, then its leading symbol is such a minor combination. This is true because v differs from some minor word by a polynomial of degree <k.

## 2. Joint collapse theorem

For a nonempty subset F of the input cube write 1_F for its Boolean indicator. Define the collapse subspace

$$
K_F=\ker(E\longrightarrow B|_F/(P|_F)),
$$

where the map restricts the functions to F and takes the quotient by restricted low-degree polynomials. It is well defined since changing a representative by a member of P changes its restriction by a member of P|_F. It includes functions that become low degree on F, not only functions becoming zero.

If F is nonempty and deg(1_F)<k, then K_F intersect T=0. Indeed if v in V represents a nonzero T class in K_F, with degree d>=k, there exists p in P agreeing with v on F. Therefore v 1_F=p 1_F. By leading-symbol injectivity the left side has degree d+deg(1_F), and the right has degree at most k-1+deg(1_F), contradiction. This proof uses actual target minor geometry and arbitrary lower-degree additions.

Now take ANY family of fibres F_i, with nonempty common intersection F and deg(1_F)<k. Because restricting further preserves agreement with a low-degree polynomial, every K_(F_i) lies in K_F. Hence the projection onto the SAME hidden quotient H is injective on their sum:

$$
\boxed{\dim\left(\sum_i K_{F_i}\right)
=\dim\pi_H\left(\sum_i K_{F_i}\right)\le h_k.}
$$

In particular any linear relation among their hidden images must already be a relation among their filtered available classes. This is stronger than independent per-selector bounds: distinct collapse directions from separate controls cannot share a hidden direction unless the actual classes already overlap. No sum of independent lower bounds is used. Compatibility is a common input point, not a separate choice of a favourable fibre for each selector.

A version at an arbitrary common-indicator degree e follows by the same proof: any nonzero member of T in the sum has degree <=e, since a higher degree would contradict leading-symbol injectivity. Thus high-degree visible cancellation beyond e is excluded, even when e>=k. No upper bound on e solely from the number of arbitrary nonlinear controls is asserted.

For a bank of controls q_1,...,q_b, choose a common input z and take F_i={x:q_i(x)=q_i(z)}. Then F contains z and its indicator is the product of the literals 1+q_i+q_i(z). Hence deg(1_F)<=sum_i deg q_i. More generally use a basis of the controls modulo constants to determine the common fibre, paying only the sum of the degrees of those basis functions. This includes the exact affine rank budget. One may use the actual indicator degree if smaller. Any budget <k certifies the common hidden capacity above.

## 3. Actual gate acquisition charge

Let g_i=u_i v_i be actual chronological gates, with both operands in V_(i-1). Call index i a filtered innovation if g_i is not in V_(i-1)+P. These indices are exactly the independent directions in E; their count is D_k at completion. This follows by sequential dimension increments, even if an earlier gate was nonredundant before quotienting by P.

Select ANY collection S of these indices such that at each index one actual operand lies in a common control bank, modulo constants. Choose a common input z for all controls. For each i in S let q_i be its controlling operand and w_i its other operand; replace g_i in the accounting by

$$
c_i=g_i+q_i(z)w_i.
$$

This is an available function, zero on the respective control fibre. It differs from g_i by an earlier available function. The classes of c_i in E are independent: in any nontrivial relation take the largest index i, whose coefficient of g_i cannot be cancelled by the earlier terms modulo P. Every such class belongs to the collapse subspace of that control fibre. Thus if the common fibre has indicator degree <k,

$$
\boxed{|S|\le h_k.}
$$

This applies to arbitrary nonlinear control functions and arbitrary chronological reuse, with actual operands, not freely chosen alternative factorization. Reusing a control incurs no extra weight in the common-fibre degree budget. Distinct gate collections cannot be summed when their controls exceed that budget; the common quotient itself accounts for all permitted overlap.

Define the degree-weighted coverage of an actual history as the largest number of filtered innovations controlled by a bank whose joint fibre has nonzero indicator of degree <k. The theorem bounds this coverage by h_k, without requiring efficient search over controls. In a completed determinant history T is nonzero for k<=m, so D_k>h_k. It is therefore IMPOSSIBLE to cover all filtered innovations by such a bank. Equivalently any bank covering all of them has EVERY nonempty common fibre indicator of degree >=k. At k=m this is an exact terminal joint cancellation constraint.

A quantitative corollary: if A_b filtered innovations have an operand of degree at most b, where 1<=b<k, choose any min(A_b,floor((k-1)/b)) of them and their controlling operands. The degree of a common nonempty fibre is at most their number times b. Therefore

$$
h_k\ge\min(A_b,\lfloor(k-1)/b\rfloor).
$$

If every filtered innovation has such an operand and T is nonzero, it follows that h_k>=floor((k-1)/b) and D_k>=floor((k-1)/b)+1. In particular at k=m, in a history whose top-degree innovations all have an affine operand, h_m>=m-1 and D_m>=m. If h_m<m-1 then at most h_m top-degree innovations have affine controls and at least one of the remaining innovations must have two nonaffine operands. This is a conditional tradeoff on actual filtered acquisitions, not a restriction of the entire circuit to affine operands, and not an additional disjoint gate charge on top of the older scalar bound.

## 4. Sharp determinant witness and the failure of unrestricted addition

For each m>=2, compute the m cofactors C_j of the first row using a direct square-free monomial construction on the remaining rows. Every intermediate has degree <=m-1 (this construction may be large; no claim of efficient cofactor acquisition). Then acquire the m products

$$
g_j=a_{1j}C_j,\qquad \det=\sum_{j=1}^m g_j.
$$

Their leading degree-m matching supports are disjoint and nonempty, so the m classes in E at k=m are independent. No earlier gate contributes to E. Among these products the only nonzero combination in M+P is their full sum, since M has only one independent degree-m leading symbol. Hence

$$
D_m=m,\quad h_m=m-1,\quad
\sum_{j=1}^m \pi_H([g_j])=0.
$$

Every proper subset is independent in H. Each individual g_j collapses when its affine row coordinate is zero. A coalition of any proper subset of the m row controls has nonempty common fibre indicator of degree at most m-1, and satisfies the theorem; the full row-zero fibre has indicator of degree exactly m, and their sum contains the determinant itself. Thus the strict degree threshold cannot be weakened to <=k. In this exact target realization the private high-degree rank bound for affine-controlled top-degree innovations is attained. This example also refutes adding all separate single-control charges even on an exact determinant circuit, since m actual independent products share only m-1 hidden quotient directions. For m=2 it is literally the two-product determinant ad+bc.

This is not a counterexample to a lower bound on the complete gate history: the private low-degree cofactor acquisition is not counted in h_m and may be expensive. Nor is it proof that all determinant histories have h_m>=m-1; the conditional operand hypothesis is essential. It establishes an unconditional upper ceiling m-1 on the MINIMUM possible top-degree hidden rank across exact realizations, irrespective of the total cost. Counting top-degree hidden directions alone cannot furnish superlinear total acquisition.

## 5. Disposition and precise remaining obligation

We now have a multi-control overlap law in the actual filtered hidden quotient, applying to whole compatible coalitions and preserving the same dependencies under reuse. A true new acquisition is an independent chronological filtered direction, not a new revealed collapse. The theorem forces a weighted cover obstruction for every successful history. Its quantitative reach is limited: the explicit row-expansion history saturates the top-layer private charge at m-1 and does not constrain the work of obtaining its cofactors. Neither the conditional affine-control bound nor the coverage rank can be added over overlapping cutoffs or different charts as independent expenses.

The remaining task is to couple lower-degree acquisition to the final cancellation. In particular, a viable strengthened contract must constrain the SAME history that produces the operand functions of the terminal innovations, without requiring it to materialize cofactors, and prove a resource cost exceeding O(m^2). The present theorem does not give that transfer. Do not repeat scalar class/rank or selected-chart arguments parked by #1517/#1528/#1538. Retain the unconditional determinant bound of #1506; no superlinear result, P/NP separation or novelty assertion.

## 6. Replay

Run python3 research/SCC-001/determinant_control_coalitions_replay.py. Pinned script bc202af40edc8615d3b03bceb01bfb488fb5d914, SHA256 db563bf18e14aeb3660910a4f108715af6c2d2dbc9f183ee65702d106efad484. Exact PASS capture 34eef456ec5c41f8875779d158349e9c: 84 seeded actual gate histories on matrix orders 2,3 and all applicable cutoffs; 840 control coalitions, 141 multiple-control coalitions, 1,677 collapse basis directions and 534 actual controlled filtered innovations; all 10 nonempty row-expansion subsets at orders 2,3. The replay computes truth-table spans, minor bases, restriction kernels and their joint projected ranks, not independent per-selector estimates. Symbolic proof establishes the universal statements; finite regression is author-side evidence only.

Boundary: FILTERED_COMMON_QUOTIENT__COMPATIBLE_CONTROL_COALITION_INJECTIVITY__ACTUAL_CHRONOLOGICAL_INNOVATION_COVER__SHARP_EXACT_DETERMINANT_ROW_CANCELLATION__LOWER_DEGREE_ACQUISITION_COUPLING_OPEN.
