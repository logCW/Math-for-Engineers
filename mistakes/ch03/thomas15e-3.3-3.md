# thomas15e-3.3-3
**Source:** Thomas Calculus 15e, 3.3 #3

## 2026-07-15
- **Mistake type:** calculation
- **Where:** First derivative of $s = 5t^3 - 3t^5$, specifically the exponent on the second term. The wrong $s'$ then propagated: you differentiated your incorrect $s'$ to get $s''$, so the second derivative was wrong as a consequence, not from an independent slip.
- **Why:** When applying the power rule to $-3t^5$ you executed the "multiply by the exponent" half (getting $-15$ as the coefficient) but skipped the "decrement the exponent" half — the same $5$ ended up used as the coefficient factor without also being reduced to $4$ on $t$. The rule $\frac{d}{dt}(t^n) = n \cdot t^{n-1}$ requires both moves; you performed only the first.
- **Lesson:** For each term of a polynomial, write out "$\text{coefficient} \times \text{exponent} \times t^{\text{exponent}-1}$" explicitly rather than pattern-matching after the first term feels smooth. The second term is where the slip tends to happen.
- **Image:** [work](images/2026-07-15-thomas15e-3.3-3.png)
