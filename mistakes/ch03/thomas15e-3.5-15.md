# thomas15e-3.5-15
**Source:** Thomas Calculus 15e, 3.5 #15

## 2026-07-21
- **Mistake type:** calculation
- **Where:** Computing $(\sec x - \tan x)'$ while applying the product rule to $y=(\sec x+\tan x)(\sec x-\tan x)$.
- **Why:** You wrote $(\sec x-\tan x)' = \sin x\sec^2x + \sec^2x$ — the same expression as $(\sec x+\tan x)'$ — instead of the correct $\sin x\sec^2x - \sec^2x$, since $\frac{d}{dx}(-\tan x) = -\sec^2x$, not $+\sec^2x$. This sign slip is also what obscured the fact that $y=\sec^2x-\tan^2x=1$ is constant, so $y'=0$ directly; done correctly, the long way through the product rule lands on the same $0$.
- **Lesson:** When two factors look similar (like $\sec x+\tan x$ and $\sec x-\tan x$), differentiate each one independently rather than reusing the first result — a flipped sign on one term changes the whole derivative. Also worth checking for an algebraic identity (like $\sec^2x-\tan^2x=1$) before committing to the product rule; it would have caught this immediately.
- **Image:** [work](images/2026-07-21-thomas15e-3.5-15.png)
