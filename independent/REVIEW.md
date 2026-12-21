# PC-1678. Independent review of the maximal Cauchy surface construction

I checked the manuscript (whose incorporated revisions appear in `PC1678.pdf` / `PC1678.tex`). References below have the manuscript's numbers. I used the original question, [1] §3.4.1, [2] Definition 1.1, Theorem 4.5 and Corollaries 2.4–2.5, [3] equations (1)–(4) and Theorem 1.2, [5] §§2–4 and [7] Theorem 1.1. This review concerns a smooth asymptotically flat, $\mathcal I^+$-regular domain of outer communications with the differentiable falloff in §1. The argument uses the compact core and the complete regular cuts in that definition. A spacelike patch ending on part of the horizon would not suffice.

## 1. Geometric conclusion

I found no obstruction to the maximal-slice theorem with the stated regular exterior assumptions. The height and flux argument does not use a condition on charge vectors. I recommend spelling out the open-surface convention in [5], the sign of the nonzero surface gravity and the matching of the asymptotic times. The details follow. Section 6 below also removes electromagnetic symmetry inheritance from this geometric conclusion.

### The stationary product and the asymptotic time

Take $s=1$ in [2, Theorem 4.5]. Its product extends to the future cuts. Choose the sign of the time so that $Kt_0=1$. In these coordinates $K$ is nonzero there and future pointing, by the past timelike gradient of $t_0$. Topological censorship applies since the null convergence condition holds. There is one asymptotic region in the chosen domain, by the no-communication assertion of [2, Theorem 2.3] applied in the globally hyperbolic domain.

If the original section at infinity is not the chosen stationary rest-frame section, there is a direct interpolation. Write $\sigma=t_\infty-t_0$, a function of the rest-frame spatial coordinates. Timelikeness of $dt_0=dt_\infty-d\sigma$ and uniform closeness to Minkowski there imply $|d\sigma|\le C$ and $|\sigma|\le CR$. Use $t_0+\chi(\log R)\sigma$. On one fixed compact annulus the strict timelike margin allows a smooth increase from $\chi=0$ to a sufficiently small $\delta>0$. Farther out arrange $|\chi'|\le c\chi$ until $\chi=1$ and keep it there. This is possible in a finite interval of $\log R$. The cone is convex, and a ball of fixed radius around $dt_\infty$ lies inside it. Hence the convex combination has margin at least $c_0\chi$ and $|\sigma d\chi|\le Cc\chi$. Choose $Cc<c_0$. The later exterior adjustment in §4 can now start arbitrarily far out.

For that adjustment, the Newton kernel difference is integrable at infinity against the source because the radial tail is bounded by $C|X|\int_{2|X|}^\infty s^{-1-\alpha}ds$. Nearer $X$, scaling gives the asserted growth. Local estimates and Liouville's theorem supply the bounded inverse with the prescribed normalization. Stationarity means there is no composition with a time-dependent metric. All contributions to the induced spatial metric from the graph slope are $O_2(R^{-2\alpha})$ or smaller. The choice $\alpha>1/2$ suffices.

### The nonzero surface gravity

On a connected Killing horizon the zeroth law also follows from the Killing-horizon identity relating the cross-sectional derivative of $\kappa$ to $\operatorname{Ric}(K,\cdot)$, since Raychaudhuri and Maxwell imply $\operatorname{Ric}(K,e_a)=0$. In the manuscript's convention $u>0$ on the outer side and $\nabla u=K$ on the horizon. If $\kappa<0$, the expansion $g^{uu}=2\kappa u+O(u^2)$ makes $\nabla u$ future timelike throughout a uniform outer collar. Every future causal curve there decreases $u$. No point there could send a future timelike curve through the collar to the asymptotic region, contrary to membership in the domain of outer communications. Thus $\kappa>0$ at each ordinary component.

## 2. Bartnik's original hypotheses

Use the **interior** of the compact truncated level as Bartnik's weakly spacelike hypersurface $S$. His (2.5) defines $\partial S=\overline S\setminus S$. The cuts are exactly this boundary. Bounding the dependence set for the closed level bounds it for the interior as well. Normalize $T=Y/\sqrt{-g(Y,Y)}$ in the fixed ambient problem.

Every point of $D(S)$ projects along the timelike flow to the truncated $t=0$ region. This also confines its stationary spatial coordinates, since the flow cylinders at the cuts are invariant. For this fixed truncation take a point $p$ on $t=0$ beyond the outer cut. Every stationary coordinate in the compact truncated region can be reached from the end. Joining paths there and waiting on the timelike end orbit gives $p\ll(t,x)$ for all sufficiently large positive $t$. A finite subcover gives a uniform threshold for this truncation. A past continuation through $p$ then misses $S$. The opposite time direction gives the other bound. Earlier and later points on an end orbit enclose the resulting compact closure in the interior of a compact causal diamond. The diamond is causally convex. Achronality there suffices for achronality in the domain.

These are the standard data on p. 152 of [5]. The prescribed curvature vanishes, so both structure conditions on p. 150 are immediate. In (3.13) the hypothetical null segment lies in $S$ with endpoints on its boundary. It is excluded even by acausality of the full time level. Thus Theorem 4.1 gives an interior regular surface. The definition on pp. 150–151 gives a homeomorphism along the integral curves of $T$. Its inverse is projection to $S$ along $Y$. Compact containment and the prescribed boundary give continuous extension of the graph to the cuts. Indeed, a limit above a cut must be a boundary point by projection and has height zero there.

Theorem 3.1 uses the unit timelike reference and its derivatives in the positive region of the comparison time. It can be applied in a slightly larger open strip with a bounded time interval around the part of the graph in question. This bounds also the zeroth-order norm of the comparison time. Smooth geometry in the rescaled frames bounds the required reference-field derivatives and Ricci tensor. In each application the nonnegative part of the graph is compact inside that strip, the differential is uniformly past timelike as a gradient, and the desired points have a fixed positive margin. The estimate is independent of the angular diameter in the scaled metric at the ordinary end.

## 3. Heights and orientations of all fluxes

In graph coordinates the density of the spatial components of the tangential projection of $K$ is $J$. This follows by differentiating the induced metric against $\partial_i f$. The Hessian of its volume density is negative definite. Along a nonzero variation $q$ the vector $(\beta\cdot q,Nq)$ cannot be proportional to $(1+\beta\cdot p,Np)$. At an interior minimum of $f-b$ equal slopes and the Hessian inequality give $\operatorname{div}J(df)\le\operatorname{div}J(db)$, excluding the lower barrier. This check needs a stationary graph only locally at contact.

In the degenerate model $h^{ss}=C^2/\Gamma$ and the radial numerator is $-C^4r^2 f_s$. All angular leading terms are multiples of the Killing field with invariant coefficients. The error $O(r^2)$ in the shift current and the changes $O(r^{3-2d})$ in the angular current are both $o(r^{2-d})$ for $0<d<1$. This yields the two required signs for $b=\pm r^{-d}$. The crude estimate $|a_j|\le C L_j$ follows by achronality against the outer boundary and uniformly timelike radial paths in the end. The oscillation on the compact stationary region is uniformly bounded, using a timelike passage through infinity and compactness of pairs. The cylindrical estimate therefore gives
\[
 \sup |\tau|\le C(e_jL_j+e_j^{1-d})=o(1)
\]
on the rescaled strip. At $z=2$ the comparison time of §6 has positive margin. Its values on the strip edges are negative. In the $Y/e_j$ flow charts the graph gradients are uniformly bounded. The angular cuts have bounded area since the flow preserves $z$ and its derivatives are bounded for these flow times. Bounded tilt confines every unit conormal to a bounded set in the reference frame. Since $K=e_j\partial_\tau$, each integrated cylindrical flux is $O(e_j)$.

For a lower barrier let $\Omega=\{f-b<\lambda\}$ next to the truncation and take a positive regular level below the interface minimum. Along the inner level the endward orientation is minus the outward conormal of $\Omega$. Strict concavity implies $\mathcal F_f(\mathrm{level})\ge\mathcal F_b(\mathrm{level})$ in that orientation. Moreover
\[
 \mathcal F_b(\mathrm{truncation})-\mathcal F_b(\mathrm{level})
 =\int_\Omega \operatorname{div}J(db)<0 .
\]
Summing all level components is valid by the divergence theorem on the complementary region, separated from the truncation. This transfers the inequality to the conserved interior flux without evaluating $df$ at a prescribed cut.

At an ordinary end $b_+=x^d-e^d$ has negative $J^x$ and negative divergence. The endward direction is decreasing $x$, so its endward flux is positive. At infinity the endward sign is increasing $R$. The external lower barrier has flux $Q_0+4\pi A+o(1)>1$. Thus escape to positive heights would give strictly positive total flux for large $j$, contradicting conservation on the compact piece bounded by interior cuts. All signs reverse for negative escape. There are only finitely many cylindrical components. Finally, for the decaying upper barrier $B(R^{-1}-R^{-1-d'})$ the error divided by the positive leading term is $O(R^{d'-\alpha}+B R^{-2+d'})$, small uniformly for $B=O(R_1)$ and $R\ge R_1$.

## 4. Limit and regularity

The globally confining function of §8 costs a uniformly small change of temporal differential because $N|dP|_h$ at the cylindrical end is $O(r^{1-d_1})$ and the radial shift derivative term is smaller. The ordinary logarithm and external linear term cost only a small constant. The resulting estimate gives local uniform ellipticity in the fixed flow charts. In these charts the smooth spacelike equation is variational and scalar. The interior gradient Hölder estimate by difference quotients followed by Schauder estimates suffices for the smooth diagonal limit. For Cauchy crossing, apply the bound on the derivative of $1/r$ separately to each visit to a cylindrical collar. All visits beginning at an interface have the same starting value. The graph height at the foot is $O_\gamma(1+|t|^d)$ because $Y$ preserves the radial coordinates there. Thus an inextendible causal curve crosses the graph. Achronality and spacelikeness exclude a second intersection even along a null segment.

At the ordinary ends the rescaling of §9 leaves Rindler time unchanged. On the fixed logarithmic strip the leading norm squared of the comparison differential is at most $-(\kappa^{-2}-b^2)/z^2$. Bounded rapidity relates this frame to one smooth at the bifurcation sphere. The extension identity $u\,dv=(X-T)d(X+T)/2$ follows directly from $v=\kappa^{-1}\log(X+T)$ up to a constant. The simultaneous sign change is an isometry. For the odd graph extension the normal graph flux is even, and the boundary residual against a smooth test function is $O(\epsilon)$ at the two faces. The uniformly spacelike Lipschitz weak solution is therefore smooth by scalar quasilinear elliptic regularity. The other scaled ends converge to their zero sections, which makes graphing in the stationary coordinates valid there without assuming the stationary vector is timelike on the cylindrical end. Linearization and local estimates yield the stated rates.

The lapse solves the Jacobi equation with nonnegative zeroth-order potential and has nonnegative limits. Interior negativity would attain a negative minimum. The strong maximum principle and the positive limit at infinity give strict positivity. Every stationary orbit crosses at least once by the bounded heights for the compact spatial region or by the preserved radial variables on the ends. The derivative of the defining function at a zero has the sign of the lapse, proving uniqueness.

## 5. Staticity only under the flux qualification

With orientation $0123$ and signature $-+++$ the definitions yield $F_{ij}=-\epsilon_{ijk}B_k$ and $(*F)_{ij}=\epsilon_{ijk}E_k$. Thus $\operatorname{Ric}(n,e_i)=2(E\times B)_i$. For the stated sign of $A$ the momentum constraint and the Killing equation give
\[
 \operatorname{div}(A(Z,\cdot))=2 Z\cdot(E\times B)-L|A|^2 .
\]
The boundary contribution vanishes by the computed rates. The other divergence is
$\operatorname{div}(\Psi B)=L|B|^2+ Z\cdot(E\times B)$.
This gives exactly the factor $1/2$ on $|A|^2$ and the claimed orientation of the flux sum. The cylindrical end is integrable even for bounded $A,B$, since the lapse cancels the inverse radial factor in the volume. The argument requires stationarity of the electromagnetic field for the global potential as given.

A common duality rotation killing every magnetic flux suffices. Vanishing of the resulting shift follows from the integrable Jacobi estimate along the escaping geodesics. The regular section for [7, Theorem 1.1] is the original stationary product section with its regular future cuts, using strict timelikeness after the shift has vanished. Independent charge directions on multiple components are not covered by the flux identity. I have no proof that their boundary sum vanishes.

## 6. Optional geometric strengthening

Symmetry inheritance of the Maxwell field is unnecessary for the near-horizon geometry. Here is a local calculation that does not require a scaling limit of a possibly nonstationary field. Write
\[
 g=2\,dv\,du+u^2Y\,dv^2+2uX_a\,dv\,dy^a+\gamma_{ab}\,dy^a dy^b .
\]
Use $K=\partial_v$, and evaluate the following coefficients at $u=0$:
$\psi=F_{vu}$, $p_a=F_{ua}$, $B_{ab}=F_{ab}$. Raychaudhuri implies $F_{va}=(*F)_{va}=0$. The $vab$ components of both closure equations imply $\partial_v B=\partial_v\psi=0$, since the horizon area form is stationary. Einstein's equation gives
\[
 \operatorname{Ric}_{ua}=2(\psi p_a+B_{ab}p^b).
\]
On the open set $\psi^2+B_{ab}B^{ab}/2>0$ the coefficient matrix is invertible. All other quantities in this equation are stationary, so $\partial_v p_a=0$ there. Closure gives $\partial_u F_{va}=\partial_a\psi$ on that set. Hence
\[
 \partial_u F^{ua}=D^a\psi-X^a\psi-X^bB_b{}^a,\qquad
 \partial_v F^{va}=0
\]
at the horizon. Taking the divergence using $\sqrt{-g}=\sqrt{\gamma}$ gives exactly [3, (2)],
\[
 (D^b-X^b)B_{ba}=-(D_a-X_a)\psi.
\]
On the interior of the zero set of $(\psi,B)$ this equation is automatic, and continuity gives it everywhere. The $ab$ and $uv$ Einstein equations at $u=0$ read
\[
 R_{ab}(\gamma)=\tfrac12 X_aX_b-D_{(a}X_{b)}
     +(\psi^2+B_{cd}B^{cd}/2)\gamma_{ab},\qquad
 Y=\tfrac12|X|^2-\tfrac12 D_aX^a-\psi^2-B_{cd}B^{cd}/2 .
\]
For example, the nonintrinsic terms in the spacetime $ab$ Ricci component are $D_{(a}X_{b)}-X_aX_b/2$. In the $uv$ component they give $Y-|X|^2/2+D_aX^a/2$. No transverse Maxwell coefficient occurs in these equations. This supplies the intrinsic data used by [3] with the correct sign convention, hence §3 of the manuscript. The geometric proof subsequently uses only the metric and the energy condition. The electromagnetic staticity calculation in §5 of this review retains the field invariance assumption.

I did not independently prove the input classification theorems or conduct a new literature search. I checked their stated hypotheses against the application. This review has no implication for the separate multiple-charge staticity question beyond the conditional conclusion above.
