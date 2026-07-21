# thomas15e-3.4-7
**Source:** Thomas Calculus 15e, 3.4 #7

## 2026-07-21
- **Mistake type:** concept
- **Where:** Part (c), "find the total distance traveled by the body from $t=0$ to $t=2$," for $s = t^3-6t^2+9t$.
- **Why:** You believed that since the correct method removes direction via absolute value (on position differences), any other quantity with direction removed via absolute value should give the same result — so you computed the average of $|a(0)|$ and $|a(2)|$ instead. But $|a(t)|$ strips the sign from *acceleration*, not from *position change*; there is no formula linking average $|a|$ over an interval to total distance traveled. The match at $[0,2]$ ($\frac{|{-12}|+|0|}{2}=6$, matching the correct distance of $6$) was numerical coincidence, not equivalence — extending the same interval to $[0,3]$ breaks it: the correct method gives distance $=|s(1)-s(0)|+|s(2)-s(1)|+|s(3)-s(2)| = 4+2+2=8$, while averaging $|a(0)|=12$ and $|a(3)|=6$ gives $9 \neq 8$.
- **Lesson:** Total distance traveled is $\int_0^2 |v(t)|\,dt$, computed exactly by evaluating $s(t)$ at the interval's endpoints and at every root of $v(t)$ inside the interval, then summing $|\Delta s|$ between consecutive points — here $v(t)=0$ at $t=1$, giving $s(0)=0, s(1)=4, s(2)=2$ and distance $=|4-0|+|2-4|=6$. There is no average-rate shortcut (velocity or acceleration) for this quantity; it is always built from position differences, split exactly at the zeros of $v(t)$.
- **Image:** [work](images/2026-07-21-thomas15e-3.4-7.png)
