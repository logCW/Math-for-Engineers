# thomas15e-3.5-33
**Source:** Thomas Calculus 15e, 3.5 #33a

## 2026-07-21
- **Mistake type:** calculation
- **Where:** Computing $y''$ for $y=\csc x$ (part a), specifically converting $\csc^2x\cot x$ into cosine-cosecant form.
- **Why:** $\csc^2x\cdot\cot x = \csc^2x\cdot\cos x\csc x = \cos x\csc^3x$ — multiplying $\csc^2x$ by an extra $\csc x$ should add the exponents ($2+1=3$). You wrote $2\cos^2x\csc^2x$ instead of the correct $2\cos^2x\csc^3x$, dropping that extra power. This numerically diverges from the correct answer (e.g. at $x=\pi/4$: yours gives $\approx3.41$, correct is $\approx4.24$).
- **Lesson:** When converting $\cot x$ to $\cos x\csc x$ inside an expression that already carries a power of $\csc x$, add the exponents as an explicit, separate step rather than combining in your head — the same caution as the exponent slip logged in `thomas15e-3.3-45`.
- **Correct answer:** $y'' = \csc^2x(\sin x+2\cos^2x\csc x) = 2\csc^3x-\csc x$.
- **Image:** [work](images/2026-07-21-thomas15e-3.5-33.png)
