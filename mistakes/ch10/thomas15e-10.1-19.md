# thomas15e-10.1-19
**Source:** Thomas Calculus 15e, 10.1 #19

## 2026-07-30
- **Mistake type:** concept
- **Where:** The final step, after correctly identifying the pattern in the sequence $0, 3, 8, 15, 24, \dots$.
- **Why:** You correctly found the gaps $3, 5, 7, 9, \dots$ and derived a valid recursive relation $a_{n+1} = a_n + 2n + 1$, but stopped there instead of solving it into the explicit closed form $a_n = n^2 - 1$ that "find a formula for the nth term" asks for. A recursive relation identifies the pattern but doesn't answer the question on its own.
- **Lesson:** When a recursion resolves to a simple polynomial pattern, take the extra step to close it into an explicit $a_n = f(n)$ before calling the problem done.
- **Image:** [work](images/2026-07-30-thomas15e-10.1-19.png)
