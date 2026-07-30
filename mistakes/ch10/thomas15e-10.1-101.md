# thomas15e-10.1-101
**Source:** Thomas Calculus 15e, 10.1 #101

## 2026-07-31
- **Mistake type:** no-approach
- **Where:** Entire problem — attempted to compute successive terms $a_2, a_3, a_4, a_5,\dots$ by direct substitution instead of using the convergence assumption.
- **Why:** You know recursive notation fine — the gap is a specific technique: for a recursively-defined sequence known to converge, you don't compute terms hoping to spot the value. You set $a_n \to L$ and $a_{n+1}\to L$ directly in the recursion and solve the resulting equation for $L$. Not knowing that technique is why you defaulted to brute-force iteration.
- **Lesson:** For a recursively defined sequence given to be convergent, substitute $L$ for both $a_n$ and $a_{n+1}$ in the recursion and solve for $L$. Use positivity/sign or the initial term to pick the correct root when the equation has more than one solution. Self-corrected same session: from $a_{n+1}=\frac{72}{1+a_n}$, the limit equation $L=\frac{72}{1+L}$ gives $L^2+L-72=0 \Rightarrow L=8$ or $L=-9$. Since $a_1=2>0$ and $a_{n+1}$ always divides a positive numerator by a positive denominator, every term stays positive, so the sequence can't converge to a negative number — ruling out $L=-9$ and leaving $L=8$.
- **Image:** [work](images/2026-07-31-thomas15e-10.1-101.png), [retry](images/2026-07-31-thomas15e-10.1-101-retry.png)
