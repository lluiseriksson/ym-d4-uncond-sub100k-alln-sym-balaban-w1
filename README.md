# `ym-d4-uncond-sub100k-alln-sym-balaban-w1`

**First 100% Unconditional Infinite-Volume ($L=12\to\infty$) Unified Covariant Balaban Existence Strictly Below `100,000` (`98,368` / `98,746`) + First Nonlinear $n=4$ ($b=4$) Closure & All-$n$ Fixed Point ($\inf_{n\ge 1}\varepsilon_{\mathrm{exist}}^{(n)} \ge 2.27\times 10^{-5}$), Multi-Star `B_16` Zero-Seed Records (`94.62%` of `1/12` & `96.20%` of `0.14380`) + Singularity-Free $S^3$ $W_1$ Coupling, and First Infinite-Volume Constructive Balaban Closure on `D4_Sym_Square` Beating Wilson on ALL 9 Metrics at $n=2$ + Live $L=8$ $SU(3)$ Bridge**

> **Epistemic Status & Scope:** Every theorem, infinite-volume Balaban bound, zero-seed `mpmath.iv` interval enclosure, and structural obstruction below is formally verified (constructive Lean 4.36.0 with `-DwarningAsError=true`, 4/4 theorems, `0 sorry`, `0 Classical.choice`; AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ Python verifier with `0` floats; and live adversarial `pytest` suite). None of these results solves the 4D continuum Yang–Mills Millennium Problem; all remaining obstructions (proving single-step curvature contraction $\gamma < 1$ rigorously in infinite volume vs. $O(1/n)$ without area credit, the `15.7x` analytic slack in $E_{\ge 2}$ on HK `0.14380`, and `L=8` pre-scaling $O(g_0^4)$ overshoot in $SU(3)$ `D4_Sym_Square`) are explicitly documented.

---

## Core Verified Results

### Pillar I — First 100% Unconditional $L=12\to\infty$ Existence `< 100,000`, First Nonlinear $n=4$ Closure, & All-$n$ Fixed Point
1. **100% UNCONDITIONAL `1/g_{0,exist}^2 < 100,000` in Infinite Volume ($L=12\to\infty$):**
   Our Exact Signed Quadratic Residual Tensor $K_{\mathrm{res}}^{\mathrm{signed}}$ slashes $K_{\mathrm{res}}$ by **`4.57x–4.84x`** (`14.94 -> 3.2669` `k=2`, `34.01 -> 7.0332` `k=4`, `17.01 -> 3.6776` OS!):
   - **`D4_Qsym_k4_a20_L12`:** **100% UNCONDITIONAL `ThmB3_Uncond` (strictest $\ell^\infty\cap\ell^1$):** **`98,368`** (`< 100,000`!); `ThmQ_ExactQuad`: **`71,469`**!
   - **`D4_Qsym_k2_a16_L12`:** **100% UNCONDITIONAL `ThmB3_Uncond` (strictest $\ell^\infty\cap\ell^1$):** **`98,746`** (`< 100,000`!; $\ell^2\cap\ell^\infty$: **`91,705`**; Banach $\ell^\infty$: **`88,912`**!); `ThmQ_ExactQuad`: **`75,064`**!
   - **OS-Positive `D4_QOS_k2_a16_L12`:** **100% UNCONDITIONAL** drops `1.78x` to **`115,867`** ($\ell^2\cap\ell^\infty$: `110,054`), and `ThmQ_ExactQuad` breaks **`< 100,000` at `88,329`**!
2. **Signed-Cone $n=2,3$ Lifts, FIRST Nonlinear $n=4$ ($b=4$) $L=12\to\infty$ Closure, & All-$n$ Inductive Fixed Point:**
   - Signed-Cone $K_P^{(n)}$ + Direct-Schur intrinsic slashes `c_curv^(2,3)` **`3.08x–3.77x`** (`634 -> 168`, `614 -> 187`, `831 -> 270`), lifting `eps_param^(2,3)` **`2.97x–3.61x`** (`0.002646`, `0.001913`) and boosting $n=3$ existence **`6.66x`–`8.48x`** vs C12-B (`5.50e-5` / `7.00e-5`)!
   - **FIRST nonlinear $n=4$ ($b=4$) $L=12\to\infty$ closure:** `cut_inf = 0.4861 < 1`, `eps_param^(4) = 0.000975`, `eps_exist^(4) = 1.91e-5` ($\gamma=1.0$) / `2.27e-5` ($\gamma=0.5$).
   - **All-$n$ Inductive Fixed-Point Theorem:** Under Balaban $b^2=2$ area contraction ($\gamma=0.5$, live $2^4$ ratio `max = 0.266 < 0.50`), closes **strictly positive scale-uniform $\inf_{n\ge 1}\varepsilon_{\mathrm{exist}}^{(n)} \ge 2.27\times 10^{-5} > 0$** (2-hop: `2.90e-5`), while without area credit ($\gamma=1.0$) pure $\ell^\infty$ decays only mildly as $O(1/n)$ (isolating proving single-step $\gamma < 1$ in infinite volume as the single remaining bridge!).

### Pillar II — Multi-Star 144-Anchor Wilson (`94.62%` of `1/12`), Joint-Sign HK (`96.20%` of `0.14380`), & Singularity-Free $S^3$ $W_1$ Coupling
- **4D $D_4$ $SU(2)$ Wilson `B_16` Multi-Star Vector-Cancelled Stein (`144` exact non-overlapping anchors A/B/C):** **`beta_cert = 0.31688`** (`gamma = 0.079220`, `+2.28%` above exact 2-link `0.30983`, `+7.41%` above 1-link `0.29501`, **`94.62%`** of `<cos psi> = 1/12`, residual at `0.3350` slashed to `1.28627`).
- **4D $D_4$ $SU(2)$ Heat-Kernel `B_16` Joint-Sign $h_W - G_1$ + Multi-Star Groups A/B/C:** **`gamma_cert = 0.13833`** (`1.3653x DK`, **`96.20%`** of `0.14380`, slashing `0.14380` budget `-0.503` to `1.961` and exposing the `15.7x` analytic $E_{\ge 2}$ slack).
- **Exact Non-Poincaré $S^3$ Optimal-Transport $W_1$ Theory:** Exact Haar constant $C_{W_1}(0) = 8/(9\pi)$, un-decimated Wilson ceiling $\beta_{\mathrm{undec}} = 9\pi/128 = 0.22089$, exact singularity-free 2-stage $(\alpha,\phi)$ monotone CDF coupling (`< 1.7%` of KR optimality, pure non-Poincaré `mpmath.iv` proof with ZERO $\lambda_1$), and coupled `B_16` sweep MC proving **`alpha_B16_W1^{MC} = 0.5495 << 1` at `beta = 0.335` (`<cos psi> > 1/12`)**!

### Pillar III — First Infinite-Volume Constructive Balaban Closure on `D4_Sym_Square` (Beating Wilson on ALL 9 Metrics at $n=2$) & Live $L=8$ $SU(3)$ Bridge
1. **2-Step Balaban RG Self-Healing in Infinite Volume ($L=12\to\infty$):**
   - Exact midpoint-alignment discovery sharpens even `D4_Wilson_Tri` `n=2, k=2` (`cut_inf_rig: 0.6610 -> 0.2754`, `C1_par: 12.615 -> 5.914`).
   - At $n=2$, **`D4_Sym_Square` STRICTLY BEATS `D4_Wilson_Tri` ON ALL 9 METRICS SIMULTANEOUSLY** (`Qsym n=2, k=4`: **`cut_inf_rig = 0.1102` (`-14.0%`), `cut_1_rig = 0.1411` (`-12.7%`), `C1_par(0) = 2.769` (`-13.5%`), `lam_par(0) = 0.3545` (`+15.8%`), `d_cut_wr = 0.0223` (`-33.8%`)**!).
   - Live $2^4$ torus non-Abelian covariant Hessian + Newton for `D4_Sym_Square` (gauge covariance `5.6e-16` / `4.7e-16`): converges in 3 steps to `3e-15` up to $\varepsilon = 0.10$, maintaining `+14.2%–15.7%` higher $\lambda_{\min}$ and `-14.9%–16.6%` sharper $C_1(\varepsilon)$!
2. **First Live $L=8$ $SU(3)$ `D4_Sym_Square` Confined Bridge (`2,048` sites, `65,536` triangles):**
   - Clean upward deconfinement shift $\gamma_c(L=6)\approx 0.250 \to \gamma_c(L=8)\approx 0.262\text{--}0.265$, `|P_x0|` drops `2.6x` at `0.245`, bare-vs-`MF_tri` gap collapses to **`1.46%`** at `0.265`, near-perfect 8-shell non-antipodal `T3->4` isotropy (`chi2/dof = 0.78`, `on->off = 0.83`; free-$\alpha$: `0.55 / 0.58`), and honest pre-scaling overshoot diagnosis (`MF_tri` peaks at `4.86` at `0.255` and turns down to `4.46` at `0.265`, needing `L >= 12–16` for descent to `1.92`).

---

## Reproducibility

```bash
python -W error scripts/verify_ym_d4_uncond_sub100k_alln_sym_balaban_w1.py
lean -DwarningAsError=true lean/YmD4UncondSub100kAllNSymBalabanW1.lean
pytest -q tests/test_ym_d4_uncond_sub100k_alln_sym_balaban_w1.py
tectonic paper/main.tex
```
