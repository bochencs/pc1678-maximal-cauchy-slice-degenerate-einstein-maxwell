# PC-1678. A maximal Cauchy slice with degenerate and nondegenerate black hole ends

## Result and scope

The question is whether a globally regular stationary exterior with a degenerate nonrotating horizon admits a maximal Cauchy hypersurface suitable for the staticity argument.

Sections 1–10 prove existence in a smooth four-dimensional asymptotically flat Einstein–Maxwell exterior. The assumptions are the regular exterior convention in sections 1–2, including complete stationarity, a compact core with regular future cuts, and the stated asymptotic decay. The stationary field generates every horizon. The proof permits several degenerate components and mixtures with nondegenerate components. It does not require axisymmetry or a global electromagnetic vector potential.

The construction gives an asymptotically orthogonal flat end, cylindrical ends at degenerate horizons, and smooth closure in local bifurcation extensions at nondegenerate horizons. The Killing lapse is positive in the interior. The lapse and shift vanish at horizon ends.

The separate staticity consequence assumes that the field inherits stationarity and that a single duality rotation eliminates all individual magnetic fluxes. This includes one component and collinear charge pairs. The geometric existence theorem has no charge alignment hypothesis. The proof does not settle mixed-horizon nonexistence for independently directed charge pairs in PC-8427.

## Guide for review

- Section 2 identifies the graph current with the flux of the tangential part of the stationary Killing field.
- Sections 3–4 give two-sided comparison functions at all ends. The intrinsic horizon equations in section 3 also cover a non-inheriting electromagnetic field.
- Section 5 verifies the compact Dirichlet hypotheses and the initial height estimate.
- Section 6 bounds the throat flux on an interior cut at twice the truncation radius. No boundary gradient estimate is required.
- Section 7 uses strict concavity and conservation to exclude escape of the central height in either direction.
- Sections 8–9 prove smooth convergence, Cauchy crossing, and the required end regularity.
- Section 10 gives the lapse argument and the signed magnetic boundary identity.

## Files and local reproduction

`PC1678.pdf` is the manuscript. `PC1678.tex` is its complete source. The bibliography identifies the inputs. The package contains no copies of the cited papers.

The exact computation in `check.py` requires Python 3 with SymPy. Version 1.14.0 was used. Run these commands from the extracted directory.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B check.py
```

The ten outputs should match `checks.txt` after its filename line. They test graph algebra, the near-horizon coordinates, leading barrier and flux signs, the electromagnetic momentum identity, and the Gaussian null Einstein–Maxwell equations. These local identities do not verify the global analytic estimates or the classification results cited in the proof.

To build the paper, run pdfLaTeX twice on the source with a TeX distribution including newtx, microtype, hyperref, titlesec, lastpage, fancyhdr and needspace. Rebuilding can change the PDF metadata and checksum.
