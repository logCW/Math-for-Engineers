# thomas15e-10.1-8
**Source:** Thomas Calculus 15e, 10.1 #8

## 2026-07-30
- **Mistake type:** misread
- **Where:** Applying the given recursion $a_{n+1} = \dfrac{a_n}{n+1}$ to compute $a_2$ through $a_4$ from $a_1 = 1$.
- **Why:** You substituted the denominator increment as $n+2$ instead of the given $n+1$ at every step ($a_2 = a_1/(1+2)$, $a_3 = a_2/(2+2)$, $a_4 = a_3/(3+2)$), carrying that misread constant through the whole computation instead of re-checking the original formula at each step.
- **Lesson:** Re-read the recursion's exact denominator before the first substitution, and re-verify it against the problem statement rather than trusting a remembered constant for later terms.
- **Image:** [work](images/2026-07-30-thomas15e-10.1-8.png)
