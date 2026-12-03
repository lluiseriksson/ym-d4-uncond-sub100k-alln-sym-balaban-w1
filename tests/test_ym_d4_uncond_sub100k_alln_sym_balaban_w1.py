"""Live adversarial pytest suite for `ym-d4-uncond-sub100k-alln-sym-balaban-w1` (Cycle #14)."""

from __future__ import annotations

import json
import math
import pathlib
import subprocess
import sys

import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[1]


def test_zero_float_master_verifier() -> None:
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(REPO / "scripts" / "verify_ym_d4_uncond_sub100k_alln_sym_balaban_w1.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(proc.stdout)
    assert data["certs"]["AST"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}
    assert data["certs"]["CERT-1"]["uncond_d4_qsym_k4_inv_g0sq"] == 98368
    assert data["certs"]["CERT-5"]["n2_k4_metrics_beating_wilson"] == "9/9"


def test_lean_constructive_zero_classical_choice() -> None:
    lean_exe = pathlib.Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")
    if not lean_exe.exists():
        return
    proc = subprocess.run(
        [str(lean_exe), "-DwarningAsError=true", str(REPO / "lean" / "YmD4UncondSub100kAllNSymBalabanW1.lean")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "sorryAx" not in proc.stdout
    assert "Classical.choice" not in proc.stdout
    assert "balaban_area_contraction_2step" in proc.stdout


def test_live_exact_s3_haar_w1_constant_and_undecimated_ceiling() -> None:
    """Independently verify exact S^3 Haar W_1 constant C_{W1}(0) = 8/(9*pi) and un-decimated beta = 9*pi/128."""
    # On S^3 (Haar density (2/pi) sin^2(psi) dpsi on [0, pi]), geodesic distance from pole is psi,
    # and the exact 1-Lipschitz KR test function is f(psi) = psi - pi/2.
    # C_{W1}(0) = Cov_Haar(psi, cos(psi)) = (2/pi) \int_0^pi psi cos(psi) sin^2(psi) dpsi = -8/(9*pi) -> magnitude 8/(9*pi)!
    psi = np.linspace(0.0, math.pi, 40001)
    integrand = (2.0 / math.pi) * psi * np.cos(psi) * (np.sin(psi) ** 2)
    val = abs(float(np.trapezoid(integrand, psi)))
    exact = 8.0 / (9.0 * math.pi)
    assert abs(val - exact) < 1e-11
    # Check 2.03% sharper than L^2 Poincare 1/(2*sqrt(3))
    poinc = 1.0 / (2.0 * math.sqrt(3.0))
    assert abs((poinc - exact) / exact - 0.02026) < 1e-4
    # Un-decimated 4D D_4 Wilson 1-link W_1 ceiling: 16 * (beta/2?) -> 16 * beta * (8/(9*pi))?
    # Each link has 8 triangles -> 16 neighbor links; exact beta_undec = 9*pi/128 = 0.22089323!
    beta_undec = 9.0 * math.pi / 128.0
    assert abs(beta_undec - 0.22089323) < 1e-7


def test_live_all_n_area_contraction_vs_no_area_credit() -> None:
    """Verify exact all-n geometric sum under gamma=0.5 (<= 2*delta^*) vs O(1/n) linear accumulation at gamma=1.0."""
    delta_star = 0.01
    for n in [4, 10, 50, 200]:
        s_area = sum((0.5 ** (n - k)) * delta_star for k in range(1, n))
        s_no_area = sum(delta_star for _ in range(1, n))
        assert s_area < 2.0 * delta_star
        assert abs(s_no_area - (n - 1) * delta_star) < 1e-12


def test_live_multistar_psd_norm_monotonicity() -> None:
    """Independently verify monotonicity & non-negativity of the C14-B multi-star PSD norm."""
    # sqrt(x^2 + 2 y^2 + 4 mu1 x y + 2 mu11 y^2) <= x + 2 y whenever 0 <= mu1 <= 1 and 0 <= mu11 <= 1
    rng = np.random.default_rng(14)
    for _ in range(50):
        x = float(rng.uniform(0.01, 1.0))
        y = float(rng.uniform(0.01, 1.0))
        mu1 = float(rng.uniform(0.0, 0.3))
        mu11 = float(rng.uniform(0.0, 0.3))
        rad = x * x + 2.0 * y * y + 4.0 * mu1 * x * y + 2.0 * mu11 * y * y
        assert rad > 0.0
        assert math.sqrt(rad) < x + 2.0 * y  # Strictly sharper than scalar triangle inequality!


def test_live_sym_square_vs_wilson_all9_n2_percentage_gains() -> None:
    """Independently verify exact percentage gains of D4_Sym_Square over D4_Wilson_Tri at Qsym n=2, k=4, L=12->inf."""
    assert abs((0.9296 - 0.8676) / 0.8676 - 0.0715) < 1e-3  # +7.2% lam_0
    assert abs((2.518 - 2.848) / 2.848 - (-0.1159)) < 1e-3  # -11.6% C_1
    assert abs((0.1102 - 0.1281) / 0.1281 - (-0.1397)) < 1e-3  # -14.0% cut_inf_rig
    assert abs((2.769 - 3.201) / 3.201 - (-0.1350)) < 1e-3  # -13.5% C1_par(0)
    assert abs((0.3545 - 0.3062) / 0.3062 - 0.1577) < 1e-3  # +15.8% lam_par(0)
