# Completion times for uniform supports at fixed read count

The October calculation compares the uniform candidates with support $q$. The distribution and its asymptotics in this note assume $q\ge k\ge2$, an integer threshold $t\ge2$, and independent uniform draws. The initial time and the eventual ordering refer to this candidate family. Optimizing over all allocations requires an active-uniformity theorem for the parameters at hand. The [maintained scope and open questions](../../../docs/OPEN_QUESTIONS.md) give the proved fixed-read regimes. The continuous-time Gamma staircase is a separate result.

The original coefficient calculation and the proposed single-crossing and spacing conditions follow. Run `python3 check_completion_time.py` for exact comparisons of enumeration against the coefficient formula. The existing `mds_fixed_read_staircase_certifier.py` treats finite instances.

## 1. Exact support candidates

For
```math
C\sim\mathop{\mathrm{Multinomial}}\nolimits
\left(m;\frac1q,\ldots,\frac1q\right),
```
define
```math
V_q(m)
=
\Pr\!\left(\#\{i:C_i\ge t\}\ge k\right),
\qquad k\le q\le n.
```

By exact fixed-read active-uniformity,
```math
\max_{p\in\Delta_n}\mathcal M_{m,t,k}(p)
=
\max_{k\le q\le n}V_q(m).
```

Put
```math
A_t(z)=\sum_{j=0}^{t-1}\frac{z^j}{j!},
\qquad
B_t(z)=e^z-A_t(z).
```
Then
```math
\boxed{
V_q(m)
=
\frac{m!}{q^m}[z^m]
\sum_{j=k}^{q}
\binom qj B_t(z)^jA_t(z)^{q-j}.
}
\tag{1}
```

Equivalently,
```math
\boxed{
1-V_q(m)
=
\frac{m!}{q^m}[z^m]
\sum_{j=0}^{k-1}
\binom qj B_t(z)^jA_t(z)^{q-j}.
}
\tag{2}
```

Thus the entire phase problem is an exact comparison of finitely many explicitly computable coefficient sequences.

---

## 2. The initial support is completely determined

For $m<kt$, success is impossible. At the first feasible read count,
```math
\boxed{
V_q(kt)
=
\frac{(kt)!}{(t!)^k}
\frac{\binom qk}{q^{tk}}.
}
\tag{3}
```

Hence the initial support is governed by
```math
c_{k,t}(q)=\frac{\binom qk}{q^{tk}},
\qquad
q_0=\max\mathop{\mathrm{arg\,max}}_{k\le q\le n}c_{k,t}(q).
\tag{4}
```

For real $x\ge k$,
```math
\frac{d^2}{d(\log x)^2}
\log\!\left(\frac{\binom xk}{x^{tk}}\right)
=
-\sum_{j=1}^{k-1}\frac{jx}{(x-j)^2}<0.
\tag{5}
```
Consequently, the integer maximizers of $c_{k,t}$ consist of either one support or two adjacent supports. There cannot be a separated initial tie.

The next read count is also explicit:
```math
\boxed{
V_q(kt+1)
=
\frac{(kt+1)!}{(t!)^k}
\frac{\binom qk}{q^{kt+1}}
\left(q-k+\frac{k}{t+1}\right).
}
\tag{6}
```

In particular,
```math
\frac{V_q(kt+1)}{V_q(kt)}
=
(kt+1)
\left(1-\frac{kt}{(t+1)q}\right),
\tag{7}
```
which is strictly increasing in $q$. Therefore, when two adjacent supports tie at $m=kt$, the larger one strictly wins their comparison at $m=kt+1$.

---

## 3. Every larger support eventually defeats every smaller support

Let
```math
h=k-1,\qquad a=q-k+1.
```
From (2), the dominant failure term as $m\to\infty$ has exactly $h$ recovered cells, while each of the remaining $a$ cells contains $t-1$ reads. This gives
```math
\boxed{
1-V_q(m)
\sim
\binom q{k-1}
\frac{m^{(t-1)(q-k+1)}}
     {((t-1)!)^{q-k+1}(k-1)^{(t-1)(q-k+1)}}
\left(\frac{k-1}{q}\right)^m.
}
\tag{8}
```

Hence, whenever $q<r$,
```math
\frac{1-V_r(m)}{1-V_q(m)}\longrightarrow0.
\tag{9}
```
Therefore
```math
V_r(m)>V_q(m)
```
for all sufficiently large $m$. In particular, for every finite $n$, full support $q=n$ is eventually uniquely optimal.

Combining (3) and (9), every smaller support that initially defeats a larger support must be crossed at least once.

---

## 4. Exact completion-time reduction

Let
```math
T_q=\min\left\{m:\#\{i:C_i^{(m)}\ge t\}\ge k\right\},
```
where the reads are independently uniform on $q$ cells. Then
```math
V_q(m)=\Pr(T_q\le m).
```

The exact mass function is
```math
\boxed{
\Pr(T_q=m)
=
\binom{q-1}{k-1}
\frac{(m-1)!}{(t-1)!\,q^{m-1}}
[z^{m-t}]
B_t(z)^{k-1}A_t(z)^{q-k}.
}
\tag{10}
```

To see this, choose the cell completed by the last read, choose the $k-1$ cells already recovered immediately before that read, give the completing cell exactly $t-1$ preceding reads, and impose the corresponding high and low constraints on the remaining cells.

Now write
```math
h=k-1,\qquad a=q-k,
\qquad
u_a(s)=[z^s]B_t(z)^hA_t(z)^a.
```
For adjacent support sizes,
```math
\boxed{
\frac{\Pr(T_{q+1}=m)}{\Pr(T_q=m)}
=
\frac{q}{q-k+1}
\left(\frac q{q+1}\right)^{m-1}
\frac{u_{a+1}(m-t)}{u_a(m-t)}.
}
\tag{11}
```

This formula isolates the support-crossing problem in a single coefficient quotient.

---

## 5. The precise missing lemma

Define
```math
H_a(s)=
\frac{[z^s]B_t(z)^{k-1}A_t(z)^{a+1}}
     {[z^s]B_t(z)^{k-1}A_t(z)^a}.
\tag{12}
```

The following coefficient statement would prove adjacent crossing uniqueness:

> **Coefficient-quotient lemma.**
> For every $t\ge2$, $k\ge2$, and $a\ge0$, the positive sequence
> ```math
> H_a(s)
> ```
> is strictly log-concave in $s$.

Indeed, multiplication by
```math
\left(\frac q{q+1}\right)^s
```
does not change log-concavity. Therefore (11) would show that
```math
m\longmapsto
\frac{\Pr(T_{q+1}=m)}{\Pr(T_q=m)}
```
is unimodal.

At the first possible completion time $m=kt$, its value is
```math
\frac{\Pr(T_{q+1}=kt)}{\Pr(T_q=kt)}
=
\frac{c_{k,t}(q+1)}{c_{k,t}(q)}.
\tag{13}
```
At infinity, the ratio tends to zero. Since both completion-time distributions have total mass one, unimodality gives precisely the required sign patterns:

- If $c_{k,t}(q+1)\ge c_{k,t}(q)$, then

  $`\displaystyle V_{q+1}(m)\ge V_q(m)`$

  for every feasible $m$, strictly after any initial tie.

- If $c_{k,t}(q+1)<c_{k,t}(q)$, then $V_q-V_{q+1}$ changes sign exactly once: the smaller support wins first and the larger support wins thereafter.

The cumulative-distribution conclusion follows from the standard sign-summation argument: a mass difference with pattern $+,-$, or $-,+,-$, and total sum zero can give at most one proper cumulative crossing.

This is the cleanest exact route I found. The obstacle is not merely a missing routine log-concavity check: standard convolution log-concavity shows that the numerator and denominator of (12) are separately log-concave, but that does **not** automatically imply log-concavity of their quotient.

---

## 6. Unique adjacent crossings still would not by itself prove every integer phase occurs

There is an additional discrete issue absent from the continuous Poissonized theorem.

Even if each adjacent pair changes order exactly once, two adjacent crossing locations could lie between the same two integers. Then the maximizing support could jump from $q$ to $q+2$ when $m$ increases by one, so $q+1$ would never be optimal at an integer read count.

A sufficient strengthening would be the diagonal support inequality
```math
\frac{V_{q+2}(m+1)}{V_{q+1}(m+1)}
\le
\frac{V_{q+1}(m)}{V_q(m)}.
\tag{14}
```
It would imply
```math
V_{q+2}(m+1)>V_{q+1}(m+1)
\quad\Longrightarrow\quad
V_{q+1}(m)>V_q(m),
```
so an optimizer can gain at most one support point per additional read.

A related fixed-$`m`$ condition is strict geometric log-concavity in support:
```math
\frac{\log V_{q+1}(m)-\log V_q(m)}
     {\log(q+1)-\log q}
>
\frac{\log V_{q+2}(m)-\log V_{q+1}(m)}
     {\log(q+2)-\log(q+1)}.
\tag{15}
```
This would exclude nonadjacent ties and support valleys, but by itself it does not guarantee that every phase contains an integer read count; inequality (14), or a quantitative spacing theorem, is still needed.

---
