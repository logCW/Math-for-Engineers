# thomas15e-10.1-51
**Source:** Thomas Calculus 15e, 10.1 #51

## 2026-07-30
- **Mistake type:** concept
- **Where:** Differentiating the denominator $2^x$ when applying L'Hôpital's rule to $\lim_{n\to\infty} \dfrac{n}{2^n}$.
- **Why:** You differentiated $2^x$ as if it were its own derivative (the way $e^x$ works), i.e. used $\dfrac{d}{dx}2^x = 2^x$ instead of the correct $\dfrac{d}{dx}2^x = 2^x\ln 2$ — dropping the $\ln 2$ factor entirely. The final answer (0, converges) still happened to hold since a missing constant factor doesn't change whether the limit is 0, but the derivative itself was wrong.
- **Lesson:** $\dfrac{d}{dx}a^x = a^x\ln a$ for any base $a$ — only $a=e$ drops the $\ln a$ factor (since $\ln e = 1$). Don't apply the $e^x$ shortcut to other bases. Self-corrected same session: $\lim_{n\to\infty}\dfrac{n}{2^n} = \lim_{x\to\infty}\dfrac{1}{2^x\ln 2} = 0$.
- **Image:** [work](images/2026-07-30-thomas15e-10.1-51.png)
