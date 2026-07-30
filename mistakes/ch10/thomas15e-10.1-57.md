# thomas15e-10.1-57
**Source:** Thomas Calculus 15e, 10.1 #57

## 2026-07-31
- **Mistake type:** concept
- **Where:** Differentiating $\ln\left(1+\frac{7}{n}\right)$ in the numerator when applying L'Hôpital's rule to $\lim_{n\to\infty} n\ln\left(1+\frac{7}{n}\right)$.
- **Why:** You treated $\ln\left(1+\frac{7}{n}\right)$ like $\ln(2x)$, where the chain-rule factor happens to cancel and leaves a "plain" $\frac{1}{x}$ derivative, because $\ln(2x)=\ln 2+\ln x$ turns the constant into an additive term with derivative $0$. That cancellation only works for a *product* inside the log. Here the inside is a *sum*, $1+\frac{7}{n}$, which has no such splitting identity — so the chain-rule factor $\frac{d}{dn}\left(1+\frac{7}{n}\right)=-\frac{7}{n^2}$ can't be dropped. Omitting it flipped the sign and magnitude of the result, turning the correct limit $+7$ into $-\infty$ and "diverges" instead of "converges to $e^7$".
- **Lesson:** Chain rule applies to every composite $f(g(n))$ — $\ln$, $\sin$, $\cos$, $e^{(\cdot)}$, all of them — and the multiplying factor is always $g'(n)$. It only disappears when $g(n)=n$ itself (so $g'(n)=1$). Don't expect constant multiples to "cancel away" outside of logs — that's a log-specific identity ($\ln(ab)=\ln a+\ln b$), not a chain-rule exception.
- **Image:** [work](images/2026-07-31-thomas15e-10.1-57.png)
