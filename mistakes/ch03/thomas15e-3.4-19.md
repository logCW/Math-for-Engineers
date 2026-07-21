# thomas15e-3.4-19
**Source:** Thomas Calculus 15e, 3.4 #19

## 2026-07-21
- **Mistake type:** concept
- **Where:** Identifying which of curves A, B, C is position $s$, velocity $v$, and acceleration $a$.
- **Why:** You answered A = position, B = velocity, C = acceleration, reasoning that a zero-crossing in the candidate velocity curve should correspond to a direction change in position — which is the right principle, but it was only checked against *one* zero-crossing. Curve C (the true position) has two turning points (a max, then a min), so the true velocity must cross zero *twice* — once at each of those points. A straight line (B) can only ever cross zero once, so it was structurally impossible for B to be the velocity, regardless of which curve had which shape. The correct assignment is C = position (two turning points, the cubic-shaped curve), A = velocity (one turning point, dipping below zero and crossing it twice — at the two $t$-values matching C's max and min), and B = acceleration (a straight line, consistent with being the derivative of the single-turning-point curve A).
- **Lesson:** When matching position/velocity/acceleration graphs, count turning points first: a curve with $n$ turning points needs its derivative to cross zero exactly $n$ times, at those same $t$-values. A straight line can only cross zero once, so it can only ever be the derivative of a curve with exactly one turning point — never a curve with two or more. Check this zero-crossing count explicitly before committing to an assignment, rather than confirming the principle on only one point.
- **Image:** [work 1](images/2026-07-21-thomas15e-3.4-19-1.png), [work 2](images/2026-07-21-thomas15e-3.4-19-2.png)
