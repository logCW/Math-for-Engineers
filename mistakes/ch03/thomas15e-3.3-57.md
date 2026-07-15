# thomas15e-3.3-57
**Source:** Thomas Calculus 15e, 3.3 #57

## 2026-07-15
- **Mistake type:** calculation
- **Where:** The $u'v$ term of the quotient rule for $y' = \frac{d}{dx}\!\left(\frac{4x}{x^2+1}\right)$ — you wrote $2(x^2+1)$ instead of $4(x^2+1)$.
- **Why:** Differentiating $u = 4x$ should give $u' = 4$, but you substituted $2$ into the numerator template. The coefficient $4$ was halved en route from "$u = 4x$" to "$u' = 4$" — whether from a transcription slip or a phantom "divide by 2" reflex — and the constant coefficient got lost between writing $u$ and writing $u'$.
- **Lesson:** For a simple $u$ like $u = kx$, write $u' = k$ *right next to* $u = kx$ on the same line before touching the quotient-rule template — the visual pairing keeps the coefficient locked. Both tangent-line evaluations at $x=0$ and $x=1$ inherited this wrong $y'$, so one bad start propagated all the way through.
- **Image:** [work](images/2026-07-15-thomas15e-3.3-57.png)
