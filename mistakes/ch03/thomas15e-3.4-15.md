# thomas15e-3.4-15
**Source:** Thomas Calculus 15e, 3.4 #15

## 2026-07-21
- **Mistake type:** concept
- **Where:** Part (c), graphing the body's speed for $0 \le t \le 10$, given the velocity graph $v=f(t)$.
- **Why:** Parts (a), (b), and (d) — reversal points, the constant-speed interval, and the acceleration graph — were all correct, so the piecewise reading of $v(t)$ itself was solid. The error was specific to turning $v(t)$ into speed: instead of reflecting every interval where $v(t)<0$ up across the $t$-axis (leaving positive intervals unchanged), you drew a simplified two-level step graph. By your own account, you got position $s$ and velocity $v$ confused partway through this step, rather than working directly from the $v(t)$ pieces you had already correctly found in part (d).
- **Lesson:** Speed is always $|v(t)|$, built directly and only from the velocity function already in hand — for each piece, keep it as is where $v(t) \ge 0$, and flip its sign where $v(t) < 0$. There is no detour through position $s(t)$ in this step; introducing it is what caused the mix-up.
- **Image:** [work](images/2026-07-21-thomas15e-3.4-15.png)
