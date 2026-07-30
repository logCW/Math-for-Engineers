# thomas15e-10.1-43
**Source:** Thomas Calculus 15e, 10.1 #43

## 2026-07-30
- **Mistake type:** concept
- **Where:** Concluding $\lim\limits_{n\to\infty} \dfrac{(-1)^{n+1}}{2n-1}$ by splitting it into $\lim(-1)^{n+1}\cdot\lim\dfrac{1}{2n-1}$.
- **Why:** The product-of-limits law was applied even though $\lim(-1)^{n+1}$ doesn't exist. The final answer (converges to $0$) is right, but the valid justification is the Sandwich Theorem / bounded-times-null argument: $\left|(-1)^{n+1}\right|\le 1$ and $\dfrac{1}{2n-1}\to 0$, so the product $\to 0$ regardless of the oscillating sign — not because two limits were multiplied together.
- **Lesson:** When one factor is bounded but has no limit, invoke the Sandwich Theorem (or "bounded times null $\to$ null") explicitly, rather than writing it as a product-of-limits split, which requires both limits to exist.
- **Image:** [work](images/2026-07-30-thomas15e-10.1-43.png)
