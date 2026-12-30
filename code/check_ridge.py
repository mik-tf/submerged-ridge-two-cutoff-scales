"""Independent SymPy, 40-digit mpmath shooting, and cancellation-free FV verification
for submerged-ridge-two-cutoff-scales.
"""
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as sp

try:
    from scipy.linalg import eigh_tridiagonal
except ImportError:  # pragma: no cover - pure-Python Sturm bisection fallback
    def eigh_tridiagonal(diag, off, eigvals_only=True, select="i", select_range=(0, 5)):
        d = [float(x) for x in diag]
        e2 = [float(x) * float(x) for x in off]
        ea = [abs(float(x)) for x in off]
        n = len(d)
        lo = min(d[i] - (ea[i - 1] if i > 0 else 0.0) - (ea[i] if i < n - 1 else 0.0) for i in range(n)) - 1.0
        hi = max(d[i] + (ea[i - 1] if i > 0 else 0.0) + (ea[i] if i < n - 1 else 0.0) for i in range(n)) + 1.0

        def count_le(x):
            cnt = 0
            p = d[0] - x
            if p <= 0.0:
                cnt += 1
            for i in range(1, n):
                if p == 0.0:
                    p = -1e-30 * (abs(d[i]) + 1.0)
                p = (d[i] - x) - e2[i - 1] / p
                if p <= 0.0:
                    cnt += 1
            return cnt

        out = []
        for k in range(select_range[0], select_range[1] + 1):
            a, b = lo, hi
            for _ in range(85):
                m = 0.5 * (a + b)
                if count_le(m) >= k + 1:
                    b = m
                else:
                    a = m
            out.append(0.5 * (a + b))
        return np.array(out)

mp.mp.dps = 40

OUT_DIR = Path(__file__).resolve().parent.parent / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def verify_sympy_identities():
    x, t, b, s, L_sym, z = sp.symbols("x t b s L_sym z", positive=True, real=True)
    v = sp.Function("v")
    vp, vv = sp.symbols("vp vv", real=True)

    # 1. Hyperbolic-tangent depth factorization
    d_sub = 1 / (1 + b**2)
    h_t = sp.simplify(1 - d_sub * (1 - t**2))
    assert sp.simplify(h_t - d_sub * (t**2 + b**2)) == 0

    # 2. Dual kinetic integrand in logarithmic coordinate s = -log t
    F_s = sp.exp(-s / 2) * v(s)
    dF_ds = sp.diff(F_s, s)
    integrand_t = sp.simplify(
        (sp.exp(s) * dF_ds**2).subs({sp.Derivative(v(s), s): vp, v(s): vv})
    )
    assert sp.simplify(integrand_t - (vp - vv / 2) ** 2) == 0

    # 3. Dual weight factorization
    w_expr = sp.simplify(
        sp.exp(-2 * s) / ((1 - sp.exp(-2 * s)) * (sp.exp(-2 * s) + sp.exp(-2 * L_sym)))
    )
    w_target = 1 / ((1 - sp.exp(-2 * s)) * (1 + sp.exp(2 * (s - L_sym))))
    assert sp.simplify(w_expr - w_target) == 0

    # 4. Tail completing-the-square identity
    X, Y = sp.symbols("X Y", real=True)
    assert sp.simplify(X**2 / 2 + Y**2 / 8 + X * Y / 2 - (X / sp.sqrt(2) + Y / (2 * sp.sqrt(2))) ** 2) == 0

    # 5. Coordinate-stretching rational identity
    assert sp.simplify(z / 3 - (1 / (1 - z / 4) - 1) - z * (1 - z) / (3 * (4 - z))) == 0

    # 6. Cauchy-Schwarz lower-bound antiderivative check
    antideriv_cs = (sp.log(1 + t) + sp.atan(t / b) / b - sp.Rational(1, 2) * sp.log(t**2 + b**2)) / (1 + b**2)
    assert sp.simplify(sp.diff(antideriv_cs, t) - 1 / ((1 + t) * (t**2 + b**2))) == 0

    # 7. Exact integral int_0^infty exp(-2y)*(1 + y/2)^2 dy = 13/16
    y_sym = sp.symbols("y_sym", nonnegative=True, real=True)
    val_13_16 = sp.integrate(sp.exp(-2 * y_sym) * (1 + y_sym / 2) ** 2, (y_sym, 0, sp.oo))
    assert sp.simplify(val_13_16 - sp.Rational(13, 16)) == 0
    return 7


def rk4_shoot_t1(b_mp, q_mp, parity, hr_val="0.001", nz=400, mid_step="0.005"):
    L_y = mp.asinh(1 / b_mp)
    sq = mp.sqrt(1 + b_mp**2)
    r0 = mp.mpf("1e-12")
    t_r0_minus = -2 * mp.sinh(r0 / 2) ** 2 + sq * mp.sinh(r0)
    u_val = mp.mpf(1) - (q_mp / (2 * (1 + b_mp**2))) * t_r0_minus
    F_val = q_mp * t_r0_minus

    def rhs(r, u_v, F_v):
        t_minus = -2 * mp.sinh(r / 2) ** 2 + sq * mp.sinh(r)
        t_plus = 2 - t_minus
        b_ch = sq * mp.cosh(r) - mp.sinh(r)
        du = -F_v / (t_minus * t_plus * b_ch)
        dF = q_mp * b_ch * u_v
        return du, dF

    r1 = min(mp.mpf("0.1"), L_y / 2)
    z0, z1 = mp.log(r0), mp.log(r1)
    hz = (z1 - z0) / nz
    z = z0
    for _ in range(nz):
        r = mp.exp(z)
        du1, dF1 = rhs(r, u_val, F_val)
        k1u, k1F = r * du1, r * dF1
        rm = mp.exp(z + hz / 2)
        du2, dF2 = rhs(rm, u_val + hz * k1u / 2, F_val + hz * k1F / 2)
        k2u, k2F = rm * du2, rm * dF2
        du3, dF3 = rhs(rm, u_val + hz * k2u / 2, F_val + hz * k2F / 2)
        k3u, k3F = rm * du3, rm * dF3
        re = mp.exp(z + hz)
        du4, dF4 = rhs(re, u_val + hz * k3u, F_val + hz * k3F)
        k4u, k4F = re * du4, re * dF4
        u_val += hz * (k1u + 2 * k2u + 2 * k3u + k4u) / 6
        F_val += hz * (k1F + 2 * k2F + 2 * k3F + k4F) / 6
        z += hz

    r_mid = max(r1, L_y - mp.mpf(3))
    segments = []
    if r_mid > r1:
        segments.append((r1, r_mid, mp.mpf(mid_step)))
    segments.append((r_mid, L_y, mp.mpf(hr_val)))

    for a_seg, b_seg, step_target in segments:
        n_steps = max(40, int(mp.ceil((b_seg - a_seg) / step_target)))
        hr = (b_seg - a_seg) / n_steps
        r = a_seg
        for _ in range(n_steps):
            k1u, k1F = rhs(r, u_val, F_val)
            k2u, k2F = rhs(r + hr / 2, u_val + hr * k1u / 2, F_val + hr * k1F / 2)
            k3u, k3F = rhs(r + hr / 2, u_val + hr * k2u / 2, F_val + hr * k2F / 2)
            k4u, k4F = rhs(r + hr, u_val + hr * k3u, F_val + hr * k3F)
            u_val += hr * (k1u + 2 * k2u + 2 * k3u + k4u) / 6
            F_val += hr * (k1F + 2 * k2F + 2 * k3F + k4F) / 6
            r += hr

    return u_val if parity == "odd" else F_val


def fv_y_eigs(b_val, n_modes=10, M=2400):
    L_y = np.arcsinh(1.0 / b_val) if b_val > 1e-12 else np.log(2.0 / b_val)
    dy = L_y / M
    y_c = (np.arange(M) + 0.5) * dy
    y_e = np.arange(1, M) * dy
    sq = np.sqrt(1.0 + b_val**2)

    def one_minus_t(y):
        r = L_y - y
        if b_val < 1e-10:
            # Exact overflow-free form of (b^2/(1+sq))*sinh(L_y - y)
            return -np.expm1(-r) + 0.5 * b_val * (
                np.exp(-y) - (b_val**2 / (1.0 + sq) ** 2) * np.exp(y)
            )
        return -np.expm1(-r) + (b_val**2 / (1.0 + sq)) * np.sinh(r)

    if b_val > 1e-10:
        dt_c = b_val * np.cosh(y_c) * dy
        b_ch_e = b_val * np.cosh(y_e)
    else:
        L_log = np.log(1.0 / b_val)
        dt_c = (0.5 * np.exp(y_c - L_log) + 0.5 * b_val * np.exp(-y_c)) * dy
        b_ch_e = 0.5 * np.exp(y_e - L_log) + 0.5 * b_val * np.exp(-y_e)

    om_e = one_minus_t(y_e)
    cond_e = om_e * (2.0 - om_e) * b_ch_e / dy
    diag_e = np.zeros(M)
    diag_e[1:] += cond_e
    diag_e[:-1] += cond_e
    off_e = -cond_e
    sw = np.sqrt(dt_c)
    ev_even = eigh_tridiagonal(
        diag_e / dt_c, off_e / (sw[:-1] * sw[1:]), eigvals_only=True, select="i", select_range=(0, n_modes // 2)
    )
    diag_o = diag_e.copy()
    diag_o[0] += 2.0 * b_val / dy
    ev_odd = eigh_tridiagonal(
        diag_o / dt_c, off_e / (sw[:-1] * sw[1:]), eigvals_only=True, select="i", select_range=(0, n_modes // 2)
    )
    return ev_even, ev_odd


def main():
    n_sym = verify_sympy_identities()
    print(f"SymPy exact identities verified: {n_sym}/{n_sym}")

    q1_rows = []
    for L_val in [2, 4, 8, 12, 16]:
        b_mp = mp.exp(-mp.mpf(L_val))
        q_est = 2 * b_mp / mp.pi
        q1 = mp.findroot(
            lambda q: rk4_shoot_t1(b_mp, q, "odd", "0.001", nz=400, mid_step="0.005"),
            (q_est * mp.mpf("0.9"), q_est * mp.mpf("2.0")),
            solver="anderson",
            tol=mp.mpf("1e-24"),
        )
        # Step-refinement self-check (fine vs coarser)
        q1_coarse = mp.findroot(
            lambda q: rk4_shoot_t1(b_mp, q, "odd", "0.002", nz=200, mid_step="0.01"),
            (q_est * mp.mpf("0.9"), q_est * mp.mpf("2.0")),
            solver="anderson",
            tol=mp.mpf("1e-24"),
        )
        shoot_err = abs(float((q1 - q1_coarse) / b_mp))
        assert shoot_err < 1e-8
        I_cs = mp.quad(lambda y: 1 / ((1 + y) * (y**2 + b_mp**2)), [0, 1])
        q1_lb = 1 / I_cs
        E_trial = b_mp**2 * mp.quad(lambda y: (1 - y**2) / (y**2 + b_mp**2), [0, 1])
        M_trial = mp.quad(lambda y: mp.atan(y / b_mp) ** 2, [0, 1])
        q1_ub = E_trial / M_trial
        assert q1 > 2 * b_mp / mp.pi
        assert q1_lb <= q1 <= q1_ub
        row = {
            "L": L_val,
            "b": float(b_mp),
            "q1_lb_over_b": float(q1_lb / b_mp),
            "q1_over_b": float(q1 / b_mp),
            "q1_ub_over_b": float(q1_ub / b_mp),
            "shoot_step_diff_over_b": shoot_err,
        }
        q1_rows.append(row)
        print(
            f"q1 L={L_val:2d}: lb={row['q1_lb_over_b']:.8f}*b < q1={row['q1_over_b']:.8f}*b "
            f"<= ub={row['q1_ub_over_b']:.8f}*b (step_diff={shoot_err:.2e})"
        )

    # Full Table 2 + j=1,2 paired cutoffs across L = 2..128
    pair_rows = []
    table2_rows = []
    q1_by_L = {r["L"]: r for r in q1_rows}
    for L_val in [2, 4, 8, 12, 16, 24, 32, 64, 128]:
        b_val = np.exp(-L_val)
        M_mesh = max(2400, 120 * L_val)
        ev_e, ev_o = fv_y_eigs(b_val, n_modes=10, M=M_mesh)
        # Direct parity indexing: ev_e[0] = q_0, ev_e[1] = q_2, ev_o[0] = q_1, ev_o[1] = q_3
        assert ev_e[1] > 0.25
        assert ev_e[1] < ev_o[1]
        sq2 = float((ev_e[1] - 0.25) * L_val**2 / np.pi**2)
        sq3 = float((ev_o[1] - 0.25) * L_val**2 / np.pi**2)
        if L_val in (2, 4, 8, 12, 16, 32, 64, 128):
            r_t2 = {
                "L": L_val,
                "M": M_mesh,
                "q2": float(ev_e[1]),
                "q3": float(ev_o[1]),
                "scaled_q2": sq2,
                "scaled_q3": sq3,
            }
            if L_val in q1_by_L:
                r_t2.update({
                    "q1_lb_over_b": q1_by_L[L_val]["q1_lb_over_b"],
                    "q1_over_b": q1_by_L[L_val]["q1_over_b"],
                    "q1_ub_over_b": q1_by_L[L_val]["q1_ub_over_b"],
                })
            table2_rows.append(r_t2)

        if L_val >= 8:
            row = {"L": L_val, "M": M_mesh}
            for j in [1, 2]:
                qev = float(ev_e[j])
                qod = float(ev_o[j])
                assert qev > 0.25
                if j * np.pi / (L_val + 6) <= 0.5:
                    lb = 0.25 + (j * np.pi / (L_val + 6)) ** 2
                    assert qev >= lb
                ub = (
                    0.25
                    + (j * np.pi / (L_val - 5)) ** 2
                    + (13 * np.pi**2 * sum(n * n for n in range(1, j + 1))) / (8 * (L_val - 5) ** 3)
                )
                assert qev < qod <= ub
                row[f"q{2*j}"] = qev
                row[f"q{2*j+1}"] = qod
                row[f"scaled_q{2*j}"] = float((qev - 0.25) * L_val**2 / np.pi**2)
                row[f"scaled_q{2*j+1}"] = float((qod - 0.25) * L_val**2 / np.pi**2)
                row[f"lb_scaled_j{j}"] = float((L_val / (L_val + 6)) ** 2 * j**2)
                row[f"ub_scaled_j{j}"] = float((ub - 0.25) * L_val**2 / np.pi**2)
            pair_rows.append(row)
            print(
                f"pairs L={L_val:3d} (M={M_mesh:5d}): j=1 [{row['scaled_q2']:.4f}, {row['scaled_q3']:.4f}], "
                f"j=2 [{row['scaled_q4']:.4f}, {row['scaled_q5']:.4f}]"
            )

    # Mesh-doubling refinement check at L=128
    ev_e128_f, ev_o128_f = fv_y_eigs(np.exp(-128), n_modes=6, M=30720)
    sq2_f = float((ev_e128_f[1] - 0.25) * 128**2 / np.pi**2)
    sq3_f = float((ev_o128_f[1] - 0.25) * 128**2 / np.pi**2)
    r128 = [r for r in pair_rows if r["L"] == 128][0]
    mesh_diff_128 = max(abs(sq2_f - r128["scaled_q2"]), abs(sq3_f - r128["scaled_q3"]))
    print(f"L=128 mesh doubling M=15360 vs M=30720 max scaled diff: {mesh_diff_128:.2e}")
    assert mesh_diff_128 < 1e-3

    # Cross-check L=16 FV (M=2400) against refined mpmath shooting
    b16 = mp.exp(-mp.mpf(16))
    ev_e16, ev_o16 = fv_y_eigs(float(b16), n_modes=6, M=2400)
    q2_mp = mp.findroot(
        lambda q: rk4_shoot_t1(b16, q, "even", "0.002", nz=300, mid_step="0.01"),
        (mp.mpf(str(ev_e16[1])) * mp.mpf("0.999"), mp.mpf(str(ev_e16[1])) * mp.mpf("1.001")),
        solver="anderson",
        tol=mp.mpf("1e-18"),
    )
    q3_mp = mp.findroot(
        lambda q: rk4_shoot_t1(b16, q, "odd", "0.002", nz=300, mid_step="0.01"),
        (mp.mpf(str(ev_o16[1])) * mp.mpf("0.999"), mp.mpf(str(ev_o16[1])) * mp.mpf("1.001")),
        solver="anderson",
        tol=mp.mpf("1e-18"),
    )
    err_q2 = abs(float(q2_mp) - float(ev_e16[1]))
    err_q3 = abs(float(q3_mp) - float(ev_o16[1]))
    assert err_q2 < 5e-6 and err_q3 < 5e-6
    print(f"L=16 mpmath vs FV (M=2400): |dq2|={err_q2:.3e}, |dq3|={err_q3:.3e}")

    # Moderate and large b universal gap q2 > 1/4
    gap_rows = []
    for b_val in [0.1, 0.3, 0.7, 1.0, 2.0, 5.0]:
        ev_e, ev_o = fv_y_eigs(b_val, n_modes=6, M=1200)
        assert ev_e[1] > 0.25
        gap_rows.append({"b": b_val, "q1": float(ev_o[0]), "q2": float(ev_e[1]), "q3": float(ev_o[1])})
        print(f"moderate b={b_val:4.1f}: q1={ev_o[0]:.6f}, q2={ev_e[1]:.6f} (>0.25), q3={ev_o[1]:.6f}")

    # Curve for Figure 1(b) across L in [1, 16]
    curve_rows = []
    for L_c in [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0]:
        b_c = float(np.exp(-L_c))
        ev_e, ev_o = fv_y_eigs(b_c, n_modes=8, M=2400)
        q1_c = float(ev_o[0])
        if L_c >= 4.0:
            b_mp_c = mp.exp(-mp.mpf(str(L_c)))
            q_est_c = 2 * b_mp_c / mp.pi
            q1_c = float(mp.findroot(
                lambda q: rk4_shoot_t1(b_mp_c, q, "odd", "0.002", nz=200, mid_step="0.01"),
                (q_est_c * mp.mpf("0.9"), q_est_c * mp.mpf("2.0")),
                solver="anderson", tol=mp.mpf("1e-20"),
            ))
        curve_rows.append({
            "L": L_c,
            "q1": q1_c,
            "q2": float(ev_e[1]),
            "q3": float(ev_o[1]),
            "q4": float(ev_e[2]),
            "q5": float(ev_o[2]),
        })

    # Physical x-ODE index match N_phys(k) == #{n >= 0 : q_n < k^2} (exact < k^2, no offset needed)
    idx_rows = []
    for b_val in [0.05, 0.2]:
        delta = 1.0 / (1.0 + b_val**2)
        ev_e, ev_o = fv_y_eigs(b_val, n_modes=12, M=2400)
        qs = np.sort(np.concatenate([ev_e, ev_o]))
        for k_test in [0.1, 0.3, 0.5, 0.8, 1.15, 1.3, 2.0]:
            L_x = 250.0 if k_test < 0.2 else 45.0
            N_x = 2000 if k_test < 0.2 else 1600
            xs = np.linspace(-L_x, L_x, N_x)
            dx = xs[1] - xs[0]
            xm = 0.5 * (xs[:-1] + xs[1:])
            h = 1.0 - delta / np.cosh(xs) ** 2
            hm = 1.0 - delta / np.cosh(xm) ** 2
            diag = np.zeros(N_x)
            diag[0] = (hm[0] + 2.0) / dx**2
            diag[-1] = (hm[-1] + 2.0) / dx**2
            diag[1:-1] = (hm[:-1] + hm[1:]) / dx**2
            diag += k_test**2 * h
            off = -hm / dx**2
            evals = eigh_tridiagonal(diag, off, eigvals_only=True, select="i", select_range=(0, 14))
            n_phys = int(np.sum(evals < k_test**2))
            n_q = int(np.sum(qs < k_test**2))
            assert n_phys == n_q
            idx_rows.append({"b": b_val, "k": k_test, "k2": k_test**2, "N_phys": n_phys, "N_q": n_q})
    print(f"Physical x-ODE index match: {len(idx_rows)}/{len(idx_rows)} exact!")

    print("\nTable 2 rows (4 decimal places for scaled pairs):")
    for r in table2_rows:
        q1s = f"{r['q1_lb_over_b']:.8f} | {r['q1_over_b']:.8f} | {r['q1_ub_over_b']:.8f}" if "q1_over_b" in r else "--- | --- | ---"
        print(f"L={r['L']:3d} (M={r['M']:5d}): {q1s} | {r['scaled_q2']:.4f} | {r['scaled_q3']:.4f}")

    paper_md = OUT_DIR.parent / "paper.md"
    if paper_md.exists():
        import re
        text = paper_md.read_text(encoding="utf-8")
        row_map = {r["L"]: r for r in table2_rows}
        matched_rows = set()
        for line in text.splitlines():
            m = re.match(r"^\|\s*\$(\d+)\$\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$", line.strip())
            if not m:
                continue
            L_val = int(m.group(1))
            if L_val not in row_map:
                continue
            r = row_map[L_val]
            cells = [m.group(i).strip().replace("$", "") for i in range(2, 7)]
            if "q1_over_b" in r:
                assert cells[0] == f"{r['q1_lb_over_b']:.8f}", f"L={L_val} lb mismatch: {cells[0]}"
                assert cells[1] == f"{r['q1_over_b']:.8f}", f"L={L_val} shot mismatch: {cells[1]}"
                assert cells[2] == f"{r['q1_ub_over_b']:.8f}", f"L={L_val} ub mismatch: {cells[2]}"
            else:
                assert cells[0] == "n/a" and cells[1] == "n/a" and cells[2] == "n/a"
            star = "^*" if L_val <= 5 else ""
            assert cells[3] == f"{r['scaled_q2']:.4f}{star}", f"L={L_val} q2 mismatch: {cells[3]}"
            assert cells[4] == f"{r['scaled_q3']:.4f}{star}", f"L={L_val} q3 mismatch: {cells[4]}"
            matched_rows.add(L_val)
        assert matched_rows == set(row_map.keys()), f"Table 2 missing rows: {set(row_map) - matched_rows}"
        print(f"Table 2 transcription vs paper.md: {len(matched_rows)}/{len(matched_rows)} exact (with stars for L<=5)!")

    summary = {
        "sympy_identities": n_sym,
        "q1_shooting": q1_rows,
        "table2": table2_rows,
        "paired_cutoffs": pair_rows,
        "l128_mesh_doubling_diff": mesh_diff_128,
        "l16_mpmath_vs_fv": {"err_q2": err_q2, "err_q3": err_q3},
        "moderate_b_gap": gap_rows,
        "panel_b_curve": curve_rows,
        "index_match": idx_rows,
        "status": "ALL PASS",
    }
    (OUT_DIR / "ridge_data.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("ALL PASS")


if __name__ == "__main__":
    main()
