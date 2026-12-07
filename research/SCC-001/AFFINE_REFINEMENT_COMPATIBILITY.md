# SCC-001: common-history affine refinement compatibility

Author-derived exploratory mathematics, exact finite regression; no independent adjudication, Lean certification, novelty or complexity-class separation claim. Continues CUBIC_EXTENSION_OBSTRUCTION.md (#1487, merge 462d95a86ba3ef7eb548acfb9d7a34b3896d72fe) and GATE_LABELLED_AFFINE_FRONTIER.md at research base 0a21038654c18d880edf6b996f64f2f48d118047. One Boolean output, free affine operations, charged AND, unrestricted reuse. No auxiliary outputs.

## 1. Hierarchy of necessary compatibility

Every t-AND circuit induces an adaptive affine decision tree of depth <=t with affine leaves: on each current region all old functions are affine, so split on one affine operand of the next gate to make its product affine. Constant operands need no split. The same actual global gate may induce different affine queries on different existing cells. This relaxation and state transport were proved in GATE_LABELLED_AFFINE_FRONTIER.md; no novelty claim for the parity-decision-tree method.

For 0<=t<=n, refine shallow leaves with independent affine queries until all have dimension d=n-t, preserving their output. Necessary conditions from weakest to strongest:

1. Every point belongs to an affine d-flat on which f is affine.
2. The cube admits a disjoint partition into such flats.
3. Such a partition can be obtained by recursive complementary affine hyperplane splits.

Neither reverse implication holds even for a single cubic output on five inputs. An arbitrary partition does not entail a legal common first query. A tree is still a relaxation, not sufficient for a t-AND circuit.

## 2. Exact quantitative common-history demand

For affine C, set e_0(C) to the minimum number of disagreements between f on C and any affine label on C. For 1<=k<=dim C, define

$$
e_k(C)=\min_{C=C_0\sqcup C_1}\left(e_{k-1}(C_0)+e_{k-1}(C_1)\right),
$$

over complementary affine hyperplane pairs of C. The recursion is exact for the best full depth-k adaptive affine tree: every such tree must choose one common split before its children, and conversely minimizing child trees can be joined. Trees of smaller depth can be padded without changing error. For every t-AND circuit g,

$$
|\{x:f(x)\ne g(x)\}|\ge e_t(\mathbb F_2^n)\qquad(0\le t\le n).
$$

The recursion also holds for nonnegative fixed point weights by replacing cardinalities by weighted errors. It depends on the target, not the actual circuit, but e_n=0 universally and evaluating it may be expensive.

A scalar necessary condition on a depth-t affine-leaf tree output g is divisibility of all unnormalized Walsh coefficients by 2^(n-t). On each dimension-d leaf C, the sum of (-1)^(g(x)+a.x) is zero or +/-2^d since g+a.x is affine there. Sum over the partition. The same condition holds for any disjoint affine d-flat partition; it cannot detect failure of hierarchical refinement. No novelty asserted for this divisibility argument.

## 3. Strict single-output examples and robust demand

Inputs a,b,c,d,e in bit order 0..4; truth-table bit x equals f(x). Set

$$
f_1=ab+acd+bce,\qquad f_2=ab+ac+bd+abe+cde.
$$

For t=2 each full tree has four affine three-flats. Exact enumeration:

| Quantity | f1 | f2 |
|---|---:|---:|
| Truth-table mask | 0xe8482888 | 0x9ca0e428 |
| Affine three-flats | 34 | 20 |
| Points covered | 32 | 32 |
| Disjoint partitions into four such flats | 0 | 5 |
| Hyperplanes refinable into two such flats | 1 | 0 |
| Exact depth-two trees (unordered splits) | 0 | 0 |
| Gcd of unnormalized Walsh coefficients | 4 | 8 |
| Minimum depth-two affine-tree error entries | 4 | 4 |

For f2 one disjoint partition has cell masks 0x00550055, 0x00aaaa00, 0x550000aa, 0xaa005500. Each supports an affine target restriction, and the two-step Walsh condition is satisfied. Yet no hyperplane admits a compatible two-flat split, so none of the five partitions can arise by hierarchical refinement. This is not a pointwise, disjoint-cover, or scalar divisibility obstruction. For f1 even a disjoint cover fails despite pointwise coverage.

For both targets every two-AND circuit has uniform disagreement at least 4/32=1/8. The exact tree optimum is not asserted attainable by a two-AND circuit. Four-AND witnesses give 3<=C_times(f_i)<=4:

* f1: g1=ce, g2=cd, g3=(a+g1)(b+g2), g4=g1*d. Output g3+g4, using c^2=c.
* f2: g1=(a+d)(b+c), g2=ab, g3=cd, g4=e(g2+g3). Output g1+g3+g4.

## 4. Exact finite replay

Run python3 research/SCC-001/affine_refinement_replay.py. Enumerate independent triples of distinct nonzero vectors except c=a+b, deduplicate their eight-element spans (155 directions), and translate (620 distinct flats). Every hyperplane is a level set of one of 31 nonzero linear forms (62 halves). For each half enumerate its complementary three-flat pairs (15 unordered pairs). Affine labels are restrictions of all 64 ambient affine forms; they exhaust every affine function on a cell by extending its linear functional. Each zero-error leaf is cross-checked by all pair differences. Four eight-point flats cover 32 points iff they are disjoint and cover the cube. Costs of all 930 unordered child splits and 31 first splits yield the exact tree optimum. Both gate witnesses are checked on all 32 points.

Provisional expected errors of two entries were rejected for each fixture and corrected to four; no algorithm change. Successful replay capture 159b1c90535c4daa8c067e5d35a7516a; script SHA256 eb83c113124b739a4adb3683eb90d53a6944cd639f8b59943f0a44c0b23900c4. Author-side evidence only.

## 5. Boundary and successor

Necessary relationships include internal constraints of each cell AND compatibility of all cells under a single sequence of admissible splits. This gives a robust strict witness beyond scalar granularity, without charging repeated revelation or inferring a circuit from a tree.

Next: retain synchronization across branches at the level of the actual shared gate pair, not separately realizable queries or hidden materialization. A tree alone has the input-dimension ceiling and cannot prove superlinear lower bounds.

Boundary: LOCAL_COVER_NOT_PARTITION__PARTITION_NOT_HIERARCHICAL_REFINEMENT__WALSH_DIVISIBILITY_NOT_SUFFICIENT__ROBUST_SINGLE_OUTPUT_DEMAND__GATE_LABELLED_SUPERLINEAR_CAPACITY_OPEN.
