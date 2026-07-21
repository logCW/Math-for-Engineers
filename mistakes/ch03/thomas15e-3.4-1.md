# thomas15e-3.4-1
**Source:** Thomas Calculus 15e, 3.4 #1

## 2026-07-21
- **Mistake type:** concept
- **Where:** Part (a), computing average velocity for $s = t^2 - 3t + 2$ on $[0,2]$.
- **Why:** You computed average velocity as $\frac{v(2)-v(0)}{2} = \frac{1-(-3)}{2} = 2$ — the average rate of change of *velocity itself*, which is the definition of average acceleration, not average velocity. Average velocity is the average rate of change of *position*: $\frac{s(2)-s(0)}{2} = \frac{0-2}{2} = -1$.
- **Lesson:** Average velocity is always $\frac{\Delta s}{\Delta t}$ (change in position over change in time) — never $\frac{\Delta v}{\Delta t}$, which is average acceleration. When a problem gives you $v(t)$ already, don't reach for velocity values to average; go back to $s(t)$.
- **Image:** [work](images/2026-07-21-thomas15e-3.4-1.png)
