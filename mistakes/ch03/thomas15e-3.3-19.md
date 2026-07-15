# thomas15e-3.3-19
**Source:** Thomas Calculus 15e, 3.3 #19

## 2026-07-15
- **Mistake type:** calculation
- **Where:** Numerator of $g'(x)$, the step that combines $2x(x + 0.5) - (x^2 - 4)$.
- **Why:** You distributed the leading minus from the quotient rule onto the $x^2$ of $(x^2 - 4)$ but not onto the $-4$ inside the parentheses — turned $-(x^2 - 4)$ into $(-x^2 - 4)$ instead of $(-x^2 + 4)$. This is the "subtract a subtraction" trap: the outer minus flipped only the first term you looked at.
- **Lesson:** When the quotient rule leaves you subtracting a parenthesized expression, expand the parentheses on paper as a separate line — write $-(x^2 - 4) = -x^2 + 4$ explicitly — before combining with the other numerator terms.
- **Image:** [work](images/2026-07-15-thomas15e-3.3-19.png)
