# thomas15e-2.4-17
**Source:** Thomas Calculus 15e, 2.4 #17

## 2026-07-13
- **Mistake type:** concept
- **Where:** Part (a) — the rewrite of $\frac{|x+2|}{x+2}$ — and Part (b), where you carried (a)'s simplification over with "same as with a."
- **Why:** In (a) you rewrote $\frac{|x+2|}{x+2}$ as $\frac{(x+2)(x+2)}{(x+2)^2} = 1$, treating $|x+2|$ as interchangeable with $(x+2)$ through an algebraic identity. That step silently assumes $x+2 > 0$. In (b) you copied the result as "same as (a)" — meaning the direction $x \to -2^{-}$ (where $x+2 < 0$ forces $|x+2| = -(x+2)$) never got a fresh sign check.
- **Lesson:** When a limit contains $\frac{|g(x)|}{g(x)}$, split by the sign of $g(x)$ as the very first step — never fold $|\cdot|$ into an algebraic simplification that hides the sign case.
- **Image:** [work](images/2026-07-13-thomas15e-2.4-17.png) — with a corrected re-attempt in [resolve](images/2026-07-13-thomas15e-2.4-17-resolve.png)
