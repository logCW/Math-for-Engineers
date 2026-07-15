# thomas15e-3.3-45
**Source:** Thomas Calculus 15e, 3.3 #45

## 2026-07-15
- **Mistake type:** calculation
- **Where:** The second derivative of $y = \frac{x^3 + 7}{x}$, in the quotient-rule application to $y' = \frac{2x^3 - 7}{x^2}$. Two independent exponent slips compounded: one in the numerator's $(2x^3)(2x)$ term, one in the denominator's $(x^2)^2$.
- **Why:** In the numerator you wrote $(2x^3)(2x) = 4x^3$ instead of $4x^4$ — you added the coefficients but forgot to add the exponents $3 + 1 = 4$; the exponent stayed at $3$ as if only the coefficient half of the multiplication counted. In the denominator you wrote $(x^2)^2 = x^3$ instead of $x^4$ — you multiplied the base by itself but didn't multiply the exponents $2 \times 2 = 4$; the exponent-of-a-power rule got flattened into a single "bump by one."
- **Lesson:** When multiplying powers of the same base, write the exponent arithmetic on paper — "$3 + 1 = 4$" for $x^3 \cdot x$, "$2 \times 2 = 4$" for $(x^2)^2$ — as a distinct step, not in your head. The two operations (add for multiplication, multiply for exponentiation) look similar and get confused when rushed.
- **Image:** [work](images/2026-07-15-thomas15e-3.3-45.png)
