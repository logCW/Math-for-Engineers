# thomas15e-3.5-21
**Source:** Thomas Calculus 15e, 3.5 #21

## 2026-07-21
- **Mistake type:** calculation
- **Where:** Applying the quotient rule to $S = \dfrac{1+\csc t}{1-\csc t}$.
- **Why:** You set up the quotient rule correctly as $\dfrac{u'v-uv'}{v^2}$ in the first line, but when carrying it forward to the next line, the sign flipped to $u'v+uv'$ — a transcription slip, not a misunderstanding of the rule itself. That single sign flip is what produced $2\cos t\csc^3t$ instead of the correct $-2\cos t\csc^2t$ (both the wrong overall sign and the extra factor of $\csc t$ trace back to this one error: $\csc t\cot t[-(1-\csc t)+(1+\csc t)] = 2\cos t\csc^3t$ vs. the correct $\csc t\cot t[-(1-\csc t)-(1+\csc t)] = -2\cos t\csc^2t$).
- **Lesson:** When carrying a formula from one line to the next, re-derive the sign from the rule itself ($u'v-uv'$) rather than transcribing from memory — a single flipped sign compounds through the rest of the simplification. You caught and corrected this on redo, landing on the correct $S' = -\dfrac{2\cos t\csc^2t}{(1-\csc t)^2}$.
- **Image:** [work](images/2026-07-21-thomas15e-3.5-21.png)
