# thomas15e-3.5-8
**Source:** Thomas Calculus 15e, 3.5 #8

## 2026-07-21
- **Mistake type:** calculation
- **Where:** Applying the quotient rule to $g(x) = \dfrac{\cos x}{\sin^2x}$, specifically the $-uv'$ term, where $u=\cos x$ and $v=\sin^2x$.
- **Why:** You made an error computing/combining the term $-(\cos x)(\sin^2x)'$. The correct value is $-(\cos x)(2\sin x\cos x) = -2\sin x\cos^2x$, giving numerator $-\sin^3x - 2\sin x\cos^2x$ and final answer $g'(x) = -\dfrac{1+\cos^2x}{\sin^3x}$. Your numerator instead produced terms like $-\sin^2x\cos^3x$, leading to a final answer of $\cos x\cot^2x - \csc x$, which disagrees numerically with the correct answer (e.g. at $x=\pi/4$: $\approx-0.71$ vs. the correct $\approx-4.24$).
- **Lesson:** When applying the quotient rule, compute $u$, $v$, $u'$, and $v'$ separately and write them down before combining — $v'=(\sin^2x)'=2\sin x\cos x$ is itself a chain-rule step, and it's easy to botch the multiplication by $u$ when doing it in your head in one pass.
- **Image:** [work](images/2026-07-21-thomas15e-3.5-8.png)
