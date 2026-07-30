# thomas15e-10.1-34
**Source:** Thomas Calculus 15e, 10.1 #34

## 2026-07-30
- **Mistake type:** concept
- **Where:** Normalizing $a_n = \dfrac{2n+1}{1-3\sqrt{n}}$ by dividing every term by $n$.
- **Why:** Dividing numerator and denominator by $n$ sent the denominator's limit to $0$ (numerator $\to 2$, denominator $\to 0$), but you kept the numerator's limit ($2$) as the final answer. Numerator and denominator don't grow at the same rate here (linear vs. $\sqrt{n}$), so dividing by $n$ isn't a valid normalization — a nonzero-over-zero form signals the sequence diverges (or that a different scaling, like dividing by $\sqrt{n}$, is needed), not that the vanishing denominator can be dropped.
- **Lesson:** Before dividing by $n$, check that numerator and denominator are actually the same order of growth. If the normalized denominator's limit comes out $0$, that's a red flag to diverge or rescale — never just report the numerator's limit.
- **Image:** [work](images/2026-07-30-thomas15e-10.1-34.png)
