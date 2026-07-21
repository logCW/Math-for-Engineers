# thomas15e-3.4-2
**Source:** Thomas Calculus 15e, 3.4 #2

## 2026-07-21
- **Mistake type:** concept
- **Where:** Part (a), computing average velocity for $s = 6t - t^2$ on $[0,6]$.
- **Why:** Same error as `thomas15e-3.4-1`: you computed $\frac{v(6)-v(0)}{6} = \frac{-6-6}{6} = -2$ instead of $\frac{s(6)-s(0)}{6} = \frac{0-0}{6} = 0$. This is $\frac{\Delta v}{\Delta t}$ (average acceleration), not $\frac{\Delta s}{\Delta t}$ (average velocity).
- **Lesson:** Average velocity is $\frac{\Delta s}{\Delta t}$, not $\frac{\Delta v}{\Delta t}$ — see [thomas15e-3.4-1](thomas15e-3.4-1.md) for the same mistake on a different problem.
- **Image:** [work](images/2026-07-21-thomas15e-3.4-2.png)
