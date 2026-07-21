# thomas15e-3.4-4
**Source:** Thomas Calculus 15e, 3.4 #4

## 2026-07-21
- **Mistake type:** concept
- **Where:** Three separate issues across parts (a), (b), and (c) for $s = \frac{t^4}{4} - t^3 + t^2$ on $[0,3]$.
- **Why:**
  (a) Same average-velocity confusion as [thomas15e-3.4-1](thomas15e-3.4-1.md) and [thomas15e-3.4-2](thomas15e-3.4-2.md): you computed $\frac{v(3)-v(0)}{3} = \frac{6-0}{3} = 2$ instead of $\frac{s(3)-s(0)}{3} = \frac{2.25-0}{3} = 0.75$.
  (b) Differentiating $v(t) = t^3 - 3t^2 + 2t$ to get acceleration, you wrote $a(t) = 3t - 6t + 2$, dropping the square on the first term (it should be $a(t) = 3t^2 - 6t + 2$). This gave $a(3) \approx 7$ instead of the correct $a(3) = 3(3)^2 - 6(3) + 2 = 11$.
  (c) For "when does the body change direction," you judged direction by whether the *position* $s(t)$ ever became negative — the way you'd read direction in oscillation about a rest position, e.g. a spring, where the sign of displacement from equilibrium tells you which side you're on. But for rectilinear motion, direction is determined by the sign of the *velocity* $v(t) = ds/dt$, not the sign of position. Here $v(t) = t(t-1)(t-2)$ is positive on $(0,1)$, negative on $(1,2)$, and positive again on $(2,3)$, so the body reverses direction twice (at $t=1$ and $t=2$) even though $s(t) \geq 0$ the entire time.
- **Lesson:**
  (a) Average velocity is $\frac{\Delta s}{\Delta t}$, not $\frac{\Delta v}{\Delta t}$.
  (b) When taking a second derivative, write out the exponent step explicitly rather than differentiating in your head.
  (c) Position tells you *where* the body is; velocity tells you *which way* it's moving. Those are independent — always check the sign of $v(t)$ for direction, never the sign of $s(t)$.
- **Image:** [work](images/2026-07-21-thomas15e-3.4-4.png)
