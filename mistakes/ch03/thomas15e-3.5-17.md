# thomas15e-3.5-17
**Source:** Thomas Calculus 15e, 3.5 #17

## 2026-07-21
- **Mistake type:** calculation
- **Where:** Applying the (triple) product rule to $f(x) = x^3\sin x\cos x$, specifically the middle term's derivative $(\sin x)'$.
- **Why:** You computed $(\sin x)' = -\cos x$ instead of the correct $+\cos x$. That single sign flip turned the second term from $+x^3\cos^2x$ into $-x^3\cos^2x$, which combined with the (correctly negative) third term $-x^3\sin^2x$ to give $-x^3(\cos^2x+\sin^2x) = -x^3$ — a valid use of the Pythagorean identity, but applied to an expression that only existed because of the earlier sign slip. The correct combination is $+x^3\cos^2x - x^3\sin^2x = x^3(\cos^2x - \sin^2x) = x^3\cos 2x$, which is not constant.
- **Lesson:** $(\sin x)' = \cos x$, always positive — double-check this explicitly when it's buried inside a longer product-rule computation, since a sign error here can accidentally produce a clean-looking (but wrong) simplification via the Pythagorean identity.
- **Image:** [work](images/2026-07-21-thomas15e-3.5-17.png)
