# WP58 — Exact compressed native tree and clock semantics

## Logical charge versus physical representation

Packed has two constructors: nil and run(n,a,b), denoting n+1
copies of decoded head a followed by decoded residual tail b.
The count is stored as a natural number, not a unary Data tree.
The mathematical decode function expands the run, but the
operational size, left, right, unaryToNat and getList functions
do not call decode. In particular size(run(n,a,b)) =
(n+1)*(size(a)+1)+size(b). Indexed lookup skips the full run
using a comparison and subtraction, even on malformed data.
All five operations commute with decode; no unique compressed
normal form or injectivity of decode is assumed.

The units measure counts syntax records plus Nat.size of every
run counter; it is not the exact byte count of an implemented
serializer. A length-delimited binary encoding can be constructed
with polynomial overhead. The explicit pack of a raw tree has
units equal to its logical node count. Unary B has units at most
Nat.size(B)+3, while logical size is 2B+1. Thus compactInput
for a raw description d and compact B has units at most
Nat.size(B)+d.size+esize(B)+5. By WP57 raw_description_size,
on the enumerated description family this is O(log(B+1)).
Its decoded native size is exactly 2B+d.size+esize(B)+3.
Initial clock and guard parameters are binary naturals calculated
from the logical size, not the size of the compressed descriptor.

## Exact native machine and cost

The stepEv and stepRet definitions are adapted from Thomas Vidick's
MIPRE MachineData.lean (Apache-2.0, pinned upstream
5926bdff5db621f44682a101007ef2fe3ae8d970). They use Packed
operations in place of Data operations; exact dispatch identities
hold for all packed raw inputs. The imported stepData_toData
theorem gives exact transport of each typed machine step, and
iteration transport follows by induction. The charge function
computes the exact original stepCost on every representation of
a valid configuration; it uses logical decoded sizes rather than
number of compressed records. A variable read still costs
size(value)+1, even if a short run descriptor represents the value.

The local compressed clock checks finality before fuel, then
remaining cost and next-configuration logical size guard. It
retains binary cost/fuel/guard values; a zero-cost step still
consumes fuel. Terminal states are absorbing. Related matches a
packed configuration with its native decoded configuration and
identical clock parameters, or relates terminal outputs by decode.
Lean proves tick_related and iterate_related. compactInitial is
related to WP57's actual outer clock on the raw input. Consequently
compact_terminal covers every raw program description, including
malformed and timeout/default outputs, with exactly the output
decoder used in WP45/WP57. The input to the attempted inner
program remains the binary encoded natural B.

## Scope and next boundary

The construction is an exact compressed simulation, not a
polynomial-time simulator in the binary budget size. One local
step uses a bounded number of tree operations; sizes and right
spine lengths can be calculated structurally on compressed
records, and lookup skips whole runs. Arithmetic cost depends
on the bit lengths of counts and logical sizes. The Lean proof
does not give a physical allocation or host-runtime bound.
There is no guarantee that arbitrary intermediate trees remain
compressible by the run grammar; even a persistent sharing
implementation may acquire many distinct records. Nor does
compression reduce the number of machine ticks. The output
decoder in compact_terminal is stated semantically using decode;
a compact comparison implementation for an explicit short target
and a compact representation bound along all runs are not supplied.
No inference of cheap certificate verification or acquisition.

WP57's exact certificate criterion transfers semantically through
this simulation. The critical next question is a costed proof
system for compressed traces/inductive invariants, including
a completeness or succinctness result for a cofinal family.
No free universal step macros, no silent reduction of logical
native charges, no unrestricted SAT lower bound, novelty claim,
or independent certification.

## Evidence

Source-locked replay rebuilds fifteen protected predecessor modules
on managed SSD, retaining pinned upstream compiled dependencies.
The executable Lean controls are separate from the proof audit;
they exercise exact packed definitions on finite raw and typed
states and a 128-bit exponentiated counter without expanding that
counter. Initial development timeout recovered with bounded logged
run; proof simplification, namespace/size and guard rewrites
corrected before exact replay.

Exact replay candidate eac3edac25a8ec66f7169133c0a36da05bc3cdbd.
All 32 theorem declarations and standard-axiom audit passed. Fifteen
protected predecessor modules freshly rebuilt; 17 stages took 121.660
seconds, 44 major faults and 2936 filesystem input blocks. WP58 and audit
took 14.835 seconds. Two unused-simp-argument linter warnings remain.
Executable controls run against the exact replayed module: 17,576 raw
configurations, 75 compressed run cases, 375 typed configurations, and
128-exponent huge-counter charge/guard/termination checks all passed.
For B=2^128 the unary descriptor uses 131 units and represents
680564733841876926926749214863536422913 logical tree nodes, without
expansion in the huge-counter check. Raw check log and source retained.
No HDD compilation or independent attestation. Protected admission is
a separate gate.
