Thirteen-turn drafts on the five-cycle
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build note.tex with "tectonic note.tex" (Tectonic 0.17.0), or run
"pdflatex note.tex" twice with Latin Modern and the packages listed
in the preamble installed. The bibliography is part of the source.

The linked Lean declaration proves nonexistence for unrestricted
positive Borda rankings. The sharp five-good threshold and menu
consequences have written proofs in the note.

Run "python3 verify.py" with Python 3.9 or later. No dependencies.
The first calculation uses Corollary 6.2(a) of arXiv:2611.41596v1,
p. 10, to restrict the possible size vectors. It assigns disjoint sets
of turns around the cycle. Each completed edge must have nonpositive
defect in both directions by Theorem 2.1 of arXiv:2612.02800v1, p. 4.
Only these two turn sets matter on this edge. All other turns belong
to third parties. Thus pruning leaves every possible universal word.
The closing edge joins vertices 5 and 1.

Expected results are 10 labelled size vectors, 0 universal words,
and for 3541235211244 the pairs of forward and reverse defects
(1, 0), (-5, -2), (-2, -1), (-1, -2), (-2, -6).

The second calculation simulates 1124234355535. Relabelling goods
makes the common ranking 0 to 12, best first. For each of the five
agents and each subset of k goods, that agent places the subset first
in increasing order and keeps the complement in increasing order.
The program simulates all picks and checks both directions of every
edge, deleting the least valuable target good for that observer.
Different choices may give the same ranking. For k = 0 through 5 the
case counts are 5, 65, 390, 1430, 3575, 6435. The corresponding maxima
of the remaining target score minus the observer's score are
0, 0, 0, 0, 0, 5.
