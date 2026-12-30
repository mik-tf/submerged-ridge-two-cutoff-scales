#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * Zero-libm C99 binary64 interval certifier for:
 *   "Two Cutoff Scales on a Nearly Exposed Submerged sech^2 Ridge"
 *
 * Uses pure IEEE-754 binary64 round-to-nearest arithmetic widened outward by
 * 1 ULP via exact uint64_t bit stepping (no <math.h>, no <fenv.h>, no -lm).
 */

typedef struct {
    double lo;
    double hi;
} iv_t;

static double bits_to_double(uint64_t u) {
    double d;
    memcpy(&d, &u, sizeof(d));
    return d;
}

static uint64_t double_to_bits(double d) {
    uint64_t u;
    memcpy(&u, &d, sizeof(u));
    return u;
}

static int iv_is_finite(double x) {
    uint64_t u = double_to_bits(x);
    uint64_t exp_bits = (u >> 52) & 0x7ffULL;
    return exp_bits != 0x7ffULL;
}

static double step_down(double x) {
    if (!iv_is_finite(x)) return x;
    if (x == 0.0) return -bits_to_double(1ULL);
    uint64_t u = double_to_bits(x);
    if (x > 0.0) {
        u -= 1ULL;
    } else {
        u += 1ULL;
    }
    return bits_to_double(u);
}

static double step_up(double x) {
    if (!iv_is_finite(x)) return x;
    if (x == 0.0) return bits_to_double(1ULL);
    uint64_t u = double_to_bits(x);
    if (x > 0.0) {
        u += 1ULL;
    } else {
        u -= 1ULL;
    }
    return bits_to_double(u);
}

static iv_t iv_make(double lo, double hi) {
    iv_t r;
    r.lo = lo;
    r.hi = hi;
    return r;
}

static iv_t iv_point(double x) {
    return iv_make(x, x);
}

static iv_t iv_add(iv_t a, iv_t b) {
    return iv_make(step_down(a.lo + b.lo), step_up(a.hi + b.hi));
}

static iv_t iv_sub(iv_t a, iv_t b) {
    return iv_make(step_down(a.lo - b.hi), step_up(a.hi - b.lo));
}

static iv_t iv_mul(iv_t a, iv_t b) {
    double p00 = a.lo * b.lo;
    double p01 = a.lo * b.hi;
    double p10 = a.hi * b.lo;
    double p11 = a.hi * b.hi;
    double mn = p00;
    double mx = p00;
    if (p01 < mn) mn = p01;
    if (p10 < mn) mn = p10;
    if (p11 < mn) mn = p11;
    if (p01 > mx) mx = p01;
    if (p10 > mx) mx = p10;
    if (p11 > mx) mx = p11;
    return iv_make(step_down(mn), step_up(mx));
}

static iv_t iv_div(iv_t a, iv_t b, int *ok) {
    if (b.lo <= 0.0 && b.hi >= 0.0) {
        *ok = 0;
        return iv_make(0.0, 0.0);
    }
    double q00 = a.lo / b.lo;
    double q01 = a.lo / b.hi;
    double q10 = a.hi / b.lo;
    double q11 = a.hi / b.hi;
    double mn = q00;
    double mx = q00;
    if (q01 < mn) mn = q01;
    if (q10 < mn) mn = q10;
    if (q11 < mn) mn = q11;
    if (q01 > mx) mx = q01;
    if (q10 > mx) mx = q10;
    if (q11 > mx) mx = q11;
    return iv_make(step_down(mn), step_up(mx));
}

static iv_t iv_abs(iv_t a) {
    if (a.lo >= 0.0) return a;
    if (a.hi <= 0.0) return iv_make(-a.hi, -a.lo);
    double mx = (-a.lo > a.hi) ? -a.lo : a.hi;
    return iv_make(0.0, mx);
}

static int iv_valid(iv_t a) {
    return iv_is_finite(a.lo) && iv_is_finite(a.hi) && (a.lo <= a.hi);
}

/* Taylor enclosure for exp(-x) on x >= 0 using alternating partial sums */
static iv_t iv_exp_neg_scalar(double x) {
    /* Alternating partial sums bracket exp(-x) between even (upper) and odd (lower)
       partial sums once k >= x; N = 32 terms with next-term remainder enclosure (valid for x <= 10). */
    iv_t sum = iv_point(1.0);
    iv_t term = iv_point(1.0);
    iv_t xv = iv_point(-x);
    for (int k = 1; k <= 32; ++k) {
        int ok = 1;
        term = iv_div(iv_mul(term, xv), iv_point((double)k), &ok);
        if (!ok) return iv_make(0.0, 1.0);
        sum = iv_add(sum, term);
    }
    /* Remainder bound: |R_32| <= |term_33| since 33 > x for x <= 10 */
    int ok = 1;
    iv_t rem = iv_abs(iv_div(iv_mul(term, xv), iv_point(33.0), &ok));
    iv_t res = iv_make(step_down(sum.lo - rem.hi), step_up(sum.hi + rem.hi));
    if (res.lo < 0.0) res.lo = 0.0;
    return res;
}

static iv_t iv_pi(void) {
    /* Certified binary64 enclosure of pi */
    return iv_make(3.141592653589793, 3.141592653589794);
}

static int certify_stretch(double denom_const, double z_max) {
    /*
     * Certify 1/(1 - z/4) - 1 <= z / denom_const across ALL of [0, z_max] via:
     *   (z/denom_const - z/(4 - z)) = z * g(z),  g(z) = (4 - denom_const - z) / (denom_const * (4 - z)).
     * Notice g(z) is strictly decreasing on [0, 4) since g(z) = (1 - denom_const/(4-z))/denom_const.
     * We verify g(z) > 0 on [0, 2^-20] via interval arithmetic, g(z)*z > 0 across 1024 subintervals
     * covering [2^-20, z_max - 2^-20], and the right-endpoint monotonicity inequality
     * 4 - denom_const - z_max >= 0 (covering [z_max - 2^-20, z_max] since g is decreasing).
     */
    if (denom_const <= 0.0 || z_max < 1.0) return 0;
    const int N = 1024;
    iv_t iv_four = iv_point(4.0);
    iv_t iv_dc = iv_point(denom_const);
    double eps = 1.0 / 1048576.0; /* 2^-20 */
    {
        int ok = 1;
        iv_t strip0 = iv_make(0.0, eps);
        iv_t factor0 = iv_div(iv_sub(iv_sub(iv_four, iv_dc), strip0), iv_mul(iv_dc, iv_sub(iv_four, strip0)), &ok);
        if (!ok || !iv_valid(factor0) || !(factor0.lo > 0.0)) {
            return 0;
        }
    }
    for (int i = 0; i < N; ++i) {
        double a = (i == 0) ? eps : ((z_max * (double)i) / (double)N);
        double b = (i == N - 1) ? (z_max - eps) : ((z_max * (double)(i + 1)) / (double)N);
        iv_t z = iv_make(a, b);
        int ok = 1;
        iv_t den_4mz = iv_sub(iv_four, z);
        iv_t num_gap = iv_sub(iv_sub(iv_four, iv_dc), z);
        iv_t prod_den = iv_mul(iv_dc, den_4mz);
        iv_t gap = iv_div(iv_mul(z, num_gap), prod_den, &ok);
        if (!ok || !iv_valid(gap) || !(gap.lo > 0.0)) {
            return 0;
        }
    }
    /* Right strip [z_max - eps, z_max]: decreasing g(z) >= g(z_max) >= 0 iff 4 - denom_const - z_max >= 0 */
    return ((4.0 - denom_const - z_max) >= 0.0) ? 1 : 0;
}

static int certify_pair_error_cases(double coeff_J, double coeff_S) {
    const int L_vals[6] = {10, 12, 16, 32, 64, 128};
    iv_t pi = iv_pi();
    iv_t pi2 = iv_mul(pi, pi);
    iv_t quarter = iv_point(0.25);

    for (int li = 0; li < 6; ++li) {
        double L_d = (double)L_vals[li];
        iv_t L = iv_point(L_d);
        iv_t L2 = iv_mul(L, L);
        iv_t Lp6_2 = iv_mul(iv_add(L, iv_point(6.0)), iv_add(L, iv_point(6.0)));
        iv_t Lm5 = iv_sub(L, iv_point(5.0));
        iv_t Lm5_2 = iv_mul(Lm5, Lm5);
        iv_t Lm5_3 = iv_mul(Lm5_2, Lm5);

        for (int j = 1; j <= 3; ++j) {
            /* Only test pairs satisfying the Theorem 1.4 lower-bound condition j*pi/(L+6) <= 1/2 */
            iv_t j_iv = iv_point((double)j);
            if (iv_mul(j_iv, pi).hi > 0.5 * (L_d + 6.0)) {
                continue;
            }
            iv_t J = iv_mul(iv_point((double)(j * j)), pi2);
            double sum_sq = (double)(j * (j + 1) * (2 * j + 1) / 6);
            int ok = 1;
            iv_t S = iv_div(iv_mul(iv_point(13.0 * sum_sq), pi2), iv_point(8.0), &ok);
            if (!ok) return 0;

            iv_t lo_q = iv_add(quarter, iv_div(J, Lp6_2, &ok));
            iv_t hi_q = iv_add(quarter, iv_add(iv_div(J, Lm5_2, &ok), iv_div(S, Lm5_3, &ok)));
            if (!ok || !iv_valid(lo_q) || !iv_valid(hi_q) || !(lo_q.hi <= hi_q.lo)) return 0;

            /* Every q in [lo_q.lo, hi_q.hi] must satisfy |L^2*(q - 1/4) - J| <= (coeff_J*J + coeff_S*S)/L */
            iv_t q_iv = iv_make(lo_q.lo, hi_q.hi);
            iv_t lhs = iv_abs(iv_sub(iv_mul(L2, iv_sub(q_iv, quarter)), J));
            iv_t rhs = iv_div(iv_add(iv_mul(iv_point(coeff_J), J), iv_mul(iv_point(coeff_S), S)), L, &ok);
            if (!ok || !iv_valid(lhs) || !iv_valid(rhs)) return 0;
            if (!(lhs.hi <= rhs.lo)) {
                return 0;
            }
        }
    }
    return 1;
}

static int certify_q1_and_tail_enclosures(double cs_pi_scale, double reserved_cap) {
    /* 1. Certify Cauchy-Schwarz lower bound 1/I_CS(b) > cs_pi_scale * b / pi
     *    via decreasing-integrand Riemann sum on [0, 1] for rational b in {1/4, 1/10, 1/50}. */
    const int b_dens[3] = {4, 10, 50};
    const int M = 2000;
    iv_t pi = iv_pi();
    int ok = 1;
    iv_t dy = iv_div(iv_point(1.0), iv_point((double)M), &ok);
    if (!ok) return 0;

    for (int bi = 0; bi < 3; ++bi) {
        iv_t b_iv = iv_div(iv_point(1.0), iv_point((double)b_dens[bi]), &ok);
        if (!ok) return 0;
        iv_t b2 = iv_mul(b_iv, b_iv);
        iv_t I_cs = iv_point(0.0);
        for (int k = 0; k < M; ++k) {
            iv_t y0 = iv_div(iv_point((double)k), iv_point((double)M), &ok);
            iv_t y1 = iv_div(iv_point((double)(k + 1)), iv_point((double)M), &ok);
            if (!ok) return 0;
            /* f(y) = 1 / ((1+y)*(y^2+b^2)) is strictly decreasing on [0,1] */
            iv_t den_hi = iv_mul(iv_add(iv_point(1.0), y0),
                                 iv_add(iv_mul(y0, y0), b2));
            iv_t den_lo = iv_mul(iv_add(iv_point(1.0), y1),
                                 iv_add(iv_mul(y1, y1), b2));
            iv_t f_lo = iv_div(iv_point(1.0), den_lo, &ok);
            iv_t f_hi = iv_div(iv_point(1.0), den_hi, &ok);
            if (!ok) return 0;
            I_cs = iv_add(I_cs, iv_mul(iv_make(f_lo.lo, f_hi.hi), dy));
        }
        iv_t q1_lb = iv_div(iv_point(1.0), I_cs, &ok);
        iv_t target = iv_div(iv_mul(iv_point(cs_pi_scale), b_iv), pi, &ok);
        if (!ok || !iv_valid(q1_lb) || !iv_valid(target)) return 0;
        if (!(q1_lb.lo > target.hi)) {
            return 0;
        }
    }

    /* 2. Certify reserved odd trial Rayleigh bound 5*r / (1 - 2*r) < reserved_cap for r = exp(-5) */
    iv_t r = iv_exp_neg_scalar(5.0);
    iv_t num = iv_mul(iv_point(5.0), r);
    iv_t den = iv_sub(iv_point(1.0), iv_mul(iv_point(2.0), r));
    iv_t ratio = iv_div(num, den, &ok);
    if (!ok || !iv_valid(ratio) || !(ratio.hi < reserved_cap)) {
        return 0;
    }

    /* 3. Certify tail weight W(T) = 1 / (1 + exp(2)) < 1/4 at T = L + 1 */
    iv_t exp_m2 = iv_exp_neg_scalar(2.0);
    iv_t W_T = iv_div(exp_m2, iv_add(iv_point(1.0), exp_m2), &ok);
    if (!ok || !iv_valid(W_T) || !(W_T.hi < 0.25)) {
        return 0;
    }
    return 1;
}

static int run_certificate(double stretch_denom, double stretch_zmax,
                           double pair_J, double pair_S,
                           double cs_scale, double reserved_cap,
                           int quiet) {
    int ok_stretch = certify_stretch(stretch_denom, stretch_zmax);
    int ok_pair = certify_pair_error_cases(pair_J, pair_S);
    int ok_q1_tail = certify_q1_and_tail_enclosures(cs_scale, reserved_cap);
    if (!quiet) {
        iv_t r = iv_exp_neg_scalar(5.0);
        int ok = 1;
        iv_t res = iv_div(iv_mul(iv_point(5.0), r),
                          iv_sub(iv_point(1.0), iv_mul(iv_point(2.0), r)), &ok);
        iv_t em2 = iv_exp_neg_scalar(2.0);
        iv_t wt = iv_div(em2, iv_add(iv_point(1.0), em2), &ok);
        printf("ridge_stretch=%s ridge_pair_error=%s q1_tail=%s\n",
               ok_stretch ? "PASS" : "FAIL",
               ok_pair ? "PASS" : "FAIL",
               ok_q1_tail ? "PASS" : "FAIL");
        printf("r_exp_m5=[%a,%a] reserved_ratio=[%a,%a] W_T=[%a,%a]\n",
               r.lo, r.hi, res.lo, res.hi, wt.lo, wt.hi);
    }
    return (ok_stretch && ok_pair && ok_q1_tail) ? 0 : 1;
}

static int run_sabotage(void) {
    /* Unsabotaged control must pass (return 0) */
    int ctrl = run_certificate(3.0, 1.0, 40.0, 8.0, 2.0, 0.25, 1);
    assert(ctrl == 0);
    /* Mutant 1: invalid stretch denominator 3.01 (tighter than 3) */
    int m1 = run_certificate(3.01, 1.0, 40.0, 8.0, 2.0, 0.25, 1);
    /* Mutant 2: invalid pair_error J coefficient 25.0 (violates L=10 worst-case bound) */
    int m2 = run_certificate(3.0, 1.0, 25.0, 8.0, 2.0, 0.25, 1);
    /* Mutant 3: invalid Cauchy-Schwarz scale 2.5 (exceeds q1_lb(0.02)/b * pi ~ 2.028) */
    int m3 = run_certificate(3.0, 1.0, 40.0, 8.0, 2.5, 0.25, 1);
    /* Mutant 4: invalid reserved trial cap 0.03 (below 5*e^{-5}/(1-2*e^{-5}) ~ 0.03415) */
    int m4 = run_certificate(3.0, 1.0, 40.0, 8.0, 2.0, 0.03, 1);
    assert(m1 != 0 && m2 != 0 && m3 != 0 && m4 != 0);

    printf("sabotage_control=%d m1_stretch=%d m2_pair=%d m3_cs=%d m4_reserved=%d\n",
           ctrl, m1, m2, m3, m4);
    if (ctrl == 0 && m1 != 0 && m2 != 0 && m3 != 0 && m4 != 0) {
        printf("SABOTAGE_SUITE=PASS (1 control passed, 4 mutants rejected)\n");
        return 0;
    }
    printf("SABOTAGE_SUITE=FAIL\n");
    return 1;
}

int main(int argc, char **argv) {
    if (argc >= 2 && strcmp(argv[1], "--selftest") == 0) {
        return run_sabotage();
    }
    int rc = run_certificate(3.0, 1.0, 40.0, 8.0, 2.0, 0.25, 0);
    if (rc != 0) {
        printf("CERT=FAIL\n");
        return 1;
    }
    printf("CERT=PASS\n");
    return 0;
}
