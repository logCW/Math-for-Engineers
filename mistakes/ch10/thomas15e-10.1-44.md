# thomas15e-10.1-44
**Source:** Thomas Calculus 15e, 10.1 #44

## 2026-07-30
- **Mistake type:** concept
- **Where:** Concluding $\lim\limits_{n\to\infty}\left(-\dfrac{1}{2}\right)^n$ by splitting it into $\lim(-1)^n\cdot\lim\left(\dfrac{1}{2}\right)^n$.
- **Why:** Same misapplication as #43 — the product-of-limits law was used even though $\lim(-1)^n$ doesn't exist. $\left(-\dfrac{1}{2}\right)^n$ is actually a geometric sequence with $|r|=\dfrac12<1$, which converges to $0$ directly; the product-of-limits step doesn't apply here.
- **Lesson:** Recognize $r^n$ with $|r|<1$ as a geometric sequence that converges to $0$ on its own — no need to split it into a product of two limits, one of which doesn't exist.
- **Image:** [work](images/2026-07-30-thomas15e-10.1-44.png)
