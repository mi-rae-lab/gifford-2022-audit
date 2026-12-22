# What the mathematical checks establish

The [machine inventory](proof_status.json) records the propositions exactly as printed by Lean. Every theorem below is a mathematical implication or construction. Its use for the [paper](https://doi.org/10.1121/10.0013428) also requires a reading of the study design, displayed quantities and analysis conventions. The checks do not recover trial scores, fit a model or determine the authors' calculations.

## The omnibus test and a boundary case

[Squares.lean](lean/Squares.lean) starts with nonnegative effect sum of squares $S$, positive error sum of squares $E$ and positive degrees $a,b$. Under this model

$$F=(S/a)/(E/b),\qquad h=S/(S+E)=Fa/(Fa+b),\qquad F=hb/((1-h)a).$$

The parameter $h$ here represents partial eta squared. Multiplying both degrees by the same positive factor preserves both ratios. With $F\ge77.405$, $a\ge2.05$ and $0<b\le18.45$, the product $Fa$ is at least $77.405\times2.05$. Even the smallest possible $h$ exceeds 0.895. Thus 0.89 cannot result by rounding this particular formula to two decimals, even when all half-unit ties are included. A model reporting an effect based on a different quantity is outside the theorem.

If the base degrees are 4 and 36, the CNC numerator forces a common multiplier at least 0.5125 and the denominator forces one at most 0.5125. The complete closed box permits precisely the pair (2.05, 18.45). Both ties must go in opposite directions to produce the printed degrees. This does not infer a degrees-of-freedom algorithm. The BabyBio example uses multiplier 0.428 and F = 112.8. It lies strictly inside both degree intervals and gives $0.925<h<0.935$. A separate inequality gives a minimum 0.30 RAU gap between the two rounded displays of 96.6 and 96.2.

## Testing two aggregate transformations without individual scores

[Angular.lean](lean/Angular.lean) and [Scores.lean](lean/Scores.lean) treat the following precise finite-length convention as a hypothesis. Let $0\le k\le n$, $x=100k/n$, $A(v)=\arcsin\sqrt v$ in radians and

$$y=46.47324337\left[A\left(\frac{k}{n+1}\right)+A\left(\frac{k+1}{n+1}\right)\right]-23.$$

The scale coefficient is the exact decimal shown. We allow real $k,n$, including the endpoints and different lengths for different observations. Averaging this transform over a group need not give the transform of the group percentage. Instead, affine lower bounds survive averaging in the correct direction.

1. Write $Q(q,u)=1-u^2/2+qu^4$. Start from $1-u^2/2\le\cos u$. The double-angle identity upgrades a bound at $u/2$ to one at $u$ with new coefficient $1/32+(1-r/8)q/4$ when $u^2\le r\le2$. Applying this three times proves $Q(0.0385,u)\le\cos u$ for $u^2\le1.96$.
2. On $0.68\le u\le1.4$, put $z=u-1.18$. A polynomial inequality for $|z|\le0.5$ bounds $1-Q(0.0385,u)^2$ by $0.85684+0.7016z-0.24z^2$. This bounds $\sin^2 u$ from above. Below and above the interval, the simpler bounds $u^2$ and 1 suffice.
3. Completing squares and substituting $u=A(v)$ gives three simultaneous lower bounds for $A(v)$ on the unit interval. They are $1.4v-0.023$, $1.455v-0.07$ and $1.41267v-0.0306$.
4. Set $p=k/n$. The sum of the transform's two arguments is $(2np+1)/(n+1)$. For $p\le1/2$ this is at least $2p$. For $p>1/2$ and $n\ge L$ it is at least $(2Lp+1)/(L+1)$. Use the first angular bound for the lower half, and the second or third for the upper half.

| Condition and reported pair | Pointwise implication | Implication for arithmetic means of the same ten observations |
|---|---|---|
| CNC 8 maxima, 81.4% and 78.2 RAU | For n ≥ 25, y ≥ 1.3x − 27 | Mean x ≥ 81.35 forces mean y ≥ 78.755. The display allows at most 78.25. |
| BabyBio CIS 16, 86.5% and 87.1 RAU | For n ≥ 100, y ≥ 1.3x − 25.2 | Mean x ≥ 86.45 forces mean y ≥ 87.185. The display allows at most 87.15. |

The contradictions apply only with those lengths, transformation, equal weighting and matching observations. Shorter effective tests, other endpoint conventions, prior rounding, different denominators for transformed and raw scores, model estimates or other aggregation require separate checks. The theorem does not decide which convention the investigators used.

## Paired observations and standardized effects

[Paired.lean](lean/Paired.lean) proves the quadratic expansion of the difference variance for two finite residual vectors with the same divisor. Cauchy–Schwarz gives $c^2\le s_X^2s_Y^2$ for their covariance $c$. Thus the correlation lies in $[-1,1]$ when both standard deviations are positive and $(s_X-s_Y)^2\le s_D^2\le(s_X+s_Y)^2$. The empirical interpretation requires correct centering, pairing and nondegenerate divisors.

For a paired t statistic on the same scale and sample, $d_z=\bar D/s_D=t/\sqrt n$. Even the smallest t values in the displayed rounding boxes, 2.35 and 1.615, give values greater than 0.685 and 0.255 respectively for ten observations. Neither reported d fits this definition. A contrasting algebraic construction takes both marginal standard deviations equal to one and the mean difference equal to $d$. Choosing $s_D=d\sqrt{10}/t$ and $r=1-5d^2/t^2$ works when $t,d>0$ and $5d^2\le2t^2$. Both displayed t,d pairs then satisfy the moment equations for an arithmetic average of marginal standard deviations. This construction leaves the marginal means, plotted errors, score bounds and exact analysis scale unconstrained.

## Single-step adjustment

[Sidak.lean](lean/Sidak.lean) proves strict increase of $1-(1-p)^m$ in $p$ for a positive integer family size on the unit interval, monotonicity in family size, the lower bound by $p$, the inverse cutoff $1-(1-\alpha)^{1/m}$ and the strict rejection criterion. An illustrative raw value of 0.039 crosses 0.05 when moving from one to two tests. At the illustrative boundary 0.004, ten and twenty tests differ. These examples make no assumption that the paper's bound is a raw p-value. If the tests were independent and each null rejection probability were the cutoff, multiplication of non-rejection probabilities would give the specified family error. The formal algebra does not supply independence or guarantee this result under arbitrary dependence.

## Real-degree F and the two-sided t reference law

[Kernel.lean](lean/Kernel.lean) uses real $a\ge1$ and $b\ge2$, covering both printed F tests and their rounding boxes. For $0\le u\le1$, set

$$w(u)=u^{a-1}(1-u^2)^{b/2-1},\quad M=\int_0^1 w(u)\,du,\quad H(v)=\frac{1}{M}\int_v^1 w(u)\,du.$$

Continuity and strict positivity on every nonempty interior interval give $M>0$. The normalized integral is one. The fundamental theorem of calculus gives the derivative of H, with strict decrease proved by positive mass between any two distinct coordinates. The intermediate value theorem and injectivity then give unique critical coordinates.

[Fisher.lean](lean/Fisher.lean) substitutes $u=\sqrt{ax/(ax+b)}$ and proves the inverse, endpoint limits, monotonicity and existence and uniqueness of a nonnegative critical statistic for every tail probability strictly between zero and one. [FisherLaw.lean](lean/FisherLaw.lean) derives the density by differentiation and simplification of the Jacobian. For $x>0$ it is

$$-\frac{d}{dx}H(u(x))=\frac{a^{a/2}b^{b/2}x^{a/2-1}}{2M(ax+b)^{(a+b)/2}}.$$

Integration over any positive finite interval equals the difference of the tails. The integral from $1/t$ to $t$ converges to one as $t$ tends to infinity. This verifies the normalization of the F density in its power-law form without relying on an integer-degree expansion or a numerical gamma function.

[Student.lean](lean/Student.lean) takes $a=1,b=9$ and uses $u=t/\sqrt{t^2+9}$ as a signed coordinate. For a nonnegative magnitude the tail is $H(u)$. Its derivative is minus twice the even density $(9/(t^2+9))^5/(6M)$. The symmetric integral is one minus that tail, and tends to one. The proof equates the two-sided tail at $|t|$ to the F upper tail at $t^2$ with degrees 1 and 9. Monotonicity and the unique nonnegative critical value follow. The Lean results establish functional identities and existence. Evaluated probabilities and critical-value brackets are separate computational checks.

## Identification examples

[Witnesses.lean](lean/Witnesses.lean) gives explicit counterexamples. Each preserves only the constraints named here.

- In tenths of a percentage point, two CNC schedules match all four fixed CIS means. One first reaches 70.6% at nine, the other at twelve. Two possible extensions agree through sixteen yet give 74.8% and 80.8% at twenty-two. A strategy change cannot select between these pure CIS extensions.
- Two hypothetical intervals centered at the BabyBio 1.1-point difference both contain zero. Half-width two falls inside a hypothetical ±5-point equivalence region and half-width six does not. Neither is an estimated interval.
- Two synthetic sets of ten changes sum to 34 and have sum of squares 292. Starting with three scores of 80 and seven of 82 gives group margins 81.4 and 84.8 in both cases. Zero versus one changes exceed ten points. This illustrative threshold has no clinical status. No claim is made that the examples reproduce the transformed tests or individual panels.
- One map copies the first input to all 22 outputs, another passes all 22 coordinates unchanged. They agree on every constant input, including an arbitrary scalar score repeated across coordinates. They differ on a perturbation of unobserved coordinates. This algebraic example illustrates why scalar responses alone require a linking model to identify independent dimensions. It makes no physical claim about implant processing.
