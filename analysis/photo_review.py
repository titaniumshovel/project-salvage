"""Project Salvage | AI analysis. No human has verified these interpretations.
Run: python analysis/photo_review.py   (NumPy, SciPy and djpeg on PATH).
No network access. Uses the published NOAA images and the declared marks.
Other originals are linked. Pixels start at top left. These simulations
test assumptions and provide no probabilities or field measurements.
"""

import hashlib
import json
import subprocess
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import Delaunay

ROOT = Path(__file__).resolve().parents[1]
AN = ROOT / "analysis"
ARR = np.array


def out(x):
    if isinstance(x, dict):
        return {k: out(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, np.ndarray)):
        return [out(v) for v in x]
    if isinstance(x, (float, np.floating)):
        return round(float(x), 5)
    if isinstance(x, (int, np.integer)) and not isinstance(x, bool):
        return int(x)
    return x


def jpg(name):
    meta = next(
        x
        for x in json.loads((ROOT / "images/sources.json").read_text())
        if x["file"] == "images/" + name
    )
    file = ROOT / meta["file"]
    assert hashlib.sha256(file.read_bytes()).hexdigest() == meta["sha256"]
    q = subprocess.check_output(["djpeg", "-rgb", str(file)]).split(b"\n", 3)
    w, h = map(int, q[1].split())
    return np.frombuffer(q[-1], np.uint8).reshape(h, w, 3).astype(float)


def direction(v):
    return v / np.linalg.norm(v)


def axis(label, hubs, tip):
    # Only use the two END hubs to predict the middle. The tip is never a fit input.
    a, b, c = np.asarray(hubs, float)
    u = direction(c - a)
    n = ARR([u[1], -u[0]])
    r = (b - a) @ u / ((c - b) @ u)
    # If each end moves within a radius e, the line can rotate through at most
    # arcsin(2e / length). Bound the normal change by that rotation chord.
    # Allow e at the closer end and a further e at the tested point.
    err = 15.0
    theta = np.arcsin(2 * err / np.linalg.norm(c - a))
    bound = abs((tip - c) @ n) - 2 * err - 2 * np.sin(theta / 2) * np.linalg.norm(tip - c)
    return {
        "label": label,
        "hubs": hubs,
        "middle_miss_px": abs((b - a) @ n),
        "tip_perpendicular_miss_px": abs((tip - c) @ n),
        "predicted_y_at_tip_x": c[1] + (tip[0] - c[0]) * u[1] / u[0],
        "lower_bound_if_ends_and_tip_each_move_15px": max(0, bound),
        "projected_bay_ratio_left_over_right": r,
        "required_left_depth_over_right_for_equal_bays": 1 / r,
        "tip_foot_on_line": tip - ((tip - c) @ n) * n,
    }


def reel():
    g = jpg("net-reel.jpg") @ ARR([0.25, 0.55, 0.20])
    assert g.shape == (338, 600)
    tip = ARR([550, 175])
    checks = [
        axis("First markings", [[270, 184], [363, 214], [482, 246]], tip),
        axis("Later markings", [[255, 193], [368, 224], [492, 260]], tip),
    ]
    # Visible bright barrel on the RIGHT, without either end rim or the point
    # under test. These exploratory windows were selected on the same photograph.
    sections = []
    for lo, hi in [(399, 471), (405, 464), (410, 459)]:
        x = np.arange(lo, hi + 1)
        y = np.arange(182, 275)
        for t in (90, 100, 110, 120, 130):
            weight = np.maximum(g[y[:, None], x] - t, 0)
            good = weight.sum(axis=0) > 0
            cy = (weight[:, good] * y[:, None]).sum(axis=0) / weight[:, good].sum(axis=0)
            m, b = np.polyfit(x[good], cy, 1)
            sections.append(
                {
                    "x": [lo, hi],
                    "brightness_floor": t,
                    "columns": int(good.sum()),
                    "slope": m,
                    "intercept": b,
                    "median_column_residual": np.median(abs(cy - (m * x[good] + b))),
                    "y_at_550": m * 550 + b,
                }
            )
    # AI-marked intersections. Uncalibrated views, no claim about which plate
    # is the same on each side. Ranges are not measurement uncertainties.
    extra = {}
    for name, x in [
        ("guide_5_markings", [195, 515, 850]),
        ("newsletter_2015_p3_638x425", [210, 315, 467]),
    ]:
        extra[name] = {
            "hub_x": x,
            "projected_ratio": (x[1] - x[0]) / (x[2] - x[1]),
            "projected_ratio_if_middle_moves_10px": [
                (v - x[0]) / (x[2] - v) for v in (x[1] - 10, x[1] + 10)
            ],
        }
    return {
        "point_tested": tip,
        "axes": checks,
        "brightness_profiles": sections,
        "comparison": extra,
        "guide_burial_scenarios": [
            {"burial": f, "divider_over_end": (306 - 16) / (389 / (1 - f) - 16)}
            for f in [0, 0.08, 0.12, 0.16]
        ],
    }


def circle(points):
    p = np.asarray(points, float)
    a, b, c = np.linalg.lstsq(np.c_[p, np.ones(len(p))], -np.sum(p * p, axis=1), rcond=None)[0]
    origin = -ARR([a, b]) / 2
    radius = np.sqrt(origin @ origin - c)
    residual = np.linalg.norm(p - origin, axis=1) - radius
    return {"center": origin, "radius": radius, "rms": np.sqrt(np.mean(residual**2))}


def curve():
    p = ARR([[345, 82], [395, 86], [435, 112], [468, 152], [492, 198]])
    return {
        "points": p,
        "all": circle(p),
        "leave_one_out": [circle(np.delete(p, i, axis=0))["radius"] for i in range(len(p))],
    }


def regression(a, b, pts, degree):
    def basis(p):
        x, y = (p - ARR([300, 180])).T / 100
        return np.column_stack(
            [np.ones(len(p)), x, y, x * x, x * y, y * y, x**3, x * x * y, x * y * y, y**3]
        )[:, : {1: 3, 2: 6, 3: 10}[degree]]

    X = basis(a)
    assert np.linalg.matrix_rank(X) == X.shape[1]
    beta = np.linalg.lstsq(X, b, rcond=None)[0]
    fit = least_squares(
        lambda z: (X @ z.reshape(-1, 2) - b).ravel(), beta.ravel(), loss="soft_l1", f_scale=2
    )
    assert fit.success
    return basis(pts) @ fit.x.reshape(-1, 2)


def house():
    data = json.loads((AN / "Pilothouse.json").read_text())
    q = np.asarray(data["frame_corners"]["pilotfront"], float)
    w = np.asarray(data["frame_corners"]["pilotwide"], float)
    cen = q.mean(1)
    res = {}
    for name in ("all", "outside"):
        pts = ARR(data["cases"][name]["points"], float)
        a, b = pts[:, :2], pts[:, 2:]
        # Same observations for both models. Support = inside the convex hull
        # of matched centers in the close image, not a probability of a match.
        row = {
            "n": len(a),
            "inside_support": (Delaunay(a).find_simplex(cen) >= 0).tolist(),
            "nearest_texture_center_px": np.linalg.norm(cen[:, None, :] - a, axis=2).min(1),
        }
        for deg in (2, 3):
            pred = regression(a, b, cen, deg)
            row["degree_" + str(deg)] = pred
        # Leave out each whole sector, NOT each match; neighbors share pixels.
        # Is the predicted nearest opening robust when an entire patch disappears?
        cells = np.floor(a / 80).astype(int)
        pred = []
        for c in np.unique(cells, axis=0):
            keep = (cells != c).any(axis=1)
            pred.append(regression(a[keep], b[keep], cen, 3))
        pred = ARR(pred)
        err = np.linalg.norm(pred - row["degree_3"], axis=2)
        row.update(
            occupied_80px_tiles=len(pred),
            max_prediction_shift_by_opening=err.max(axis=0),
            min_max_x=np.stack([pred[:, :, 0].min(0), pred[:, :, 0].max(0)], axis=1),
        )
        res[name] = row
    # Tilt of central pier. In each view average the two inner jambs at top
    # and bottom before extending toward the triangular fitting.
    jambs = []
    for label, corners, n, apex in [("wide", w, 1, [455, 65]), ("closer", q, 0, [294, 5])]:
        top = (corners[n, 1] + corners[n + 1, 0]) / 2
        bot = (corners[n, 2] + corners[n + 1, 3]) / 2
        at = top[0] + (apex[1] - top[1]) * (bot[0] - top[0]) / (bot[1] - top[1])
        jambs.append(
            {
                "view": label,
                "apex": apex,
                "top": top,
                "bottom": bot,
                "projected_center_at_apex_y": at,
                "horizontal_difference": apex[0] - at,
            }
        )
    return {
        "wide_opening_centers": w.mean(1),
        "close_centers": cen,
        "fits": res,
        "motion_after_excluding_windows": np.linalg.norm(
            res["all"]["degree_3"] - res["outside"]["degree_3"], axis=1
        ),
        "roof_fitting": jambs,
    }


# These pixels represent the drawing, never geographical locations.
# Independently traced polygon centroids at 300 dpi, relative to crop origin
# (1050,32) on the second printed page. S, H, W, R = stern, hull, house, reel.
PLAN = ARR([[939.612, 247.509], [619.129, 536.55], [224.618, 1145.195], [1363.986, 635.241]])
J_SET = {
    "first_review": [[180, 158], [244, 198], [355, 232]],
    "visual": [[176, 117], [242, 178], [354, 198]],
    "whole": [[173.432, 115.015], [243.333, 180.092], [354.761, 196.289]],
    "lower": [[175.287, 156.304], [243.27, 194.941], [358.615, 229.782]],
    "midway": [[174.36, 135.66], [243.302, 187.516], [356.688, 213.035]],
}
K_CORNERS = ARR([[190.1, 100], [412.2, 100], [472.8, 279], [100.3, 279]])
K_PICKS = ARR([[298, 187], [319, 167], [343, 157]])


def transform(src, dst, targets, flip=False):
    # Least squares solution as a complex similarity. No shear.
    def z(a):
        return a[:, 0] + 1j * a[:, 1]

    x, y, q = z(src), z(dst), z(targets)
    if flip:
        x, q = x.conjugate(), q.conjugate()
    x0 = x - x.mean()
    ratio = np.vdot(x0, y - y.mean()) / np.vdot(x0, x0)
    v = (q - x.mean()) * ratio + y.mean()
    return np.column_stack([v.real, v.imag]), float(abs(ratio))


def rank(src, dst):
    # Compare all permutations and both mirror choices. In each permutation,
    # the string gives source letters assigned to the target points in order.
    runs = []
    for perm in permutations(range(3)):
        for flip in (False, True):
            a = src[list(perm)]
            p, s = transform(a, dst, np.vstack([a, src[3:]]), flip)
            misses = []
            for i in range(3):
                keep = np.arange(3) != i
                test, _ = transform(a[keep], dst[keep], a[[i]], flip)
                misses.append(np.linalg.norm(test[0] - dst[i]))
            runs.append(
                {
                    "order": "".join("SHW"[i] for i in perm),
                    "mirror": flip,
                    "rms": np.sqrt(np.sum((p[:3] - dst) ** 2) / 3),
                    "holdout_misses": misses,
                    "reel": p[3],
                    "scale": s,
                }
            )
    return sorted(runs, key=lambda r: r["rms"])


def rectification(ratio):
    # Width/height of the unknown flat patch. Pixels above the bottom
    # are not on that plane, even if its edges really are rectangular.
    dst = ARR([[0, 0], [400 * ratio, 0], [400 * ratio, 400], [0, 400]])
    M = []
    b = []
    for (x, y), (u, v) in zip(K_CORNERS, dst):
        M.extend([[x, y, 1, 0, 0, 0, -x * u, -y * u], [0, 0, 0, x, y, 1, -x * v, -y * v]])
        b.extend([u, v])
    return np.r_[np.linalg.solve(M, b), 1].reshape(3, 3)


def warp(pt, H):
    ar = np.atleast_2d(pt)
    z = np.c_[ar, np.ones(len(ar))] @ H.T
    return z[:, :2] / z[:, 2:]


def k_marks():
    im = jpg("multibeam.jpg") @ ARR([0.25, 0.55, 0.20])
    ans = {"first_review": K_PICKS}
    for mode in ("light", "dark", "either"):
        for r in (7, 9, 11):
            result = []
            for cx, cy in K_PICKS:
                y, x = np.mgrid[cy - r : cy + r + 1, cx - r : cx + r + 1]
                a = im[y, x]
                delta = a - np.median(a)
                weights = {
                    "light": np.maximum(delta, 0),
                    "dark": np.maximum(-delta, 0),
                    "either": abs(delta),
                }[mode]
                result.append([np.average(v, weights=weights) for v in [x, y]])
            ans[f"{mode}_{2 * r + 1}"] = ARR(result)
    return ans


def sonar():
    j = {}
    for key, marks in J_SET.items():
        v = rank(PLAN, ARR(marks))
        j[key] = {
            "marks": marks,
            "winner": v[0],
            "next_rms": v[1]["rms"],
            "implied_px_per_ft": v[0]["scale"] * (104 / 8) * (300 / 288),
        }
    best = j["first_review"]["implied_px_per_ft"]
    # A sensitivity check on two proposed calibrations. Same image, but
    # one treats whole patches as the exposed beam. They need not represent it.
    stars = k_marks()
    k = []
    for ar in [0.75, 1, 1.25, 1.5, 1.75, 2]:
        H = rectification(ar)
        for key, px in stars.items():
            dst = warp(px, H)
            scores = rank(PLAN, dst)
            first = scores[0]
            raw = warp(first["reel"], np.linalg.inv(H))[0]
            k.append(
                {
                    "width_height": ar,
                    "picks": key,
                    "order": first["order"],
                    "mirror": first["mirror"],
                    "rms_rectified": first["rms"],
                    "next_rms": scores[1]["rms"],
                    "reel_px": raw,
                    "distance_to_s2": np.linalg.norm(raw - [373, 170]),
                }
            )
    return {
        "plan_SHWR": PLAN,
        "side_scan": j,
        "plane_corners": K_CORNERS,
        "multibeam_marks": stars,
        "multibeam_tests": k,
        "display_scale_test": {
            "drawing_px_per_ft_in_J": best,
            "width_in_px_if_full_19ft": best * 19,
            "beam_model_px_per_ft_if_19ft": [52 / 19, 62 / (0.75 * 19)],
            "visibility_needed_at_that_scale": [v / (19 * best) for v in (52, 62)],
        },
    }


def length_test():
    # Match the supplied random stream. Its three earlier map exercises each
    # consumed 2,000 sets of 28 normal draws. Do not change inputs by length.
    rng = np.random.default_rng(123)
    rng.standard_normal(3 * 2000 * 28)
    count = 10000
    B = np.clip(rng.normal(19, 1.5, count), 16, 22)
    f = rng.uniform(0.75, 1, count)
    ppf = rng.uniform(52, 62, count) / (f * B)
    stern = rng.uniform(38, 48, count) / ppf
    hull = rng.uniform(66, 82, count) / ppf
    mult = rng.uniform(1, 1.65, count)

    def trap(v, a, b, c, d):
        return np.minimum((v - a) / (b - a + 1e-9), (d - v) / (d - c + 1e-9)).clip(0, 1)

    def score(L, m, rule):
        rest = L - stern - hull * m
        fit = trap(rest, -2, 4, 40, 60)
        bow = trap(rest / L, *rule)
        shape = trap(L / B, 2.2, 2.7, 3.7, 4.3)
        return np.cbrt(fit * bow * shape).mean()

    a = (0.05, 0.15, 0.40, 0.55)
    b = (0, 0.12, 0.42, 0.58)

    def test(m, rule):
        return [score(L, m, rule) for L in (55, 65)]

    # Factorial separation of the two changes in the supplied models.
    combos = {
        rule_name: {mname: test(m, rule) for mname, m in [("visible", 1), ("variable", mult)]}
        for rule_name, rule in [("original_bow", a), ("changed_bow", b)]
    }
    series = [{"factor": i / 100, "scores": test(i / 100, a)} for i in range(100, 166)]
    return {
        "lengths_ft": [55, 65],
        "shape_tests": combos,
        "original_bow_fixed": series,
        "first_hundredth_favoring_65": next(
            k["factor"] for k in series if k["scores"][1] >= k["scores"][0]
        ),
    }


# Second reading: AI-selected rectangles at 216 dpi. Min and max dark pixels
# in each box, rather than traced area centers. The boxes and bar are
# reproducible from page 2 of the historical NOAA guide with check_sheet.py.
BOX_PLAN = ARR([[701.5, 164.5], [453.5, 386], [174.5, 824], [994.5, 458.5]])


def signals():
    # Stress test of the earlier choice of plan centers and field of view.
    primary = ARR(J_SET["first_review"])
    scores = rank(BOX_PLAN, primary)
    grid = []
    for a in (0.75, 1.0, 1.25, 1.50, 1.75, 2.0):
        H = rectification(a)
        kp = warp(K_PICKS, H)
        vals = rank(BOX_PLAN, kp)
        # Always show the same assumed order for the scale experiment, even
        # if another assignment wins at this ratio.
        fixed = next(r for r in vals if r["order"] == "WHS" and not r["mirror"])
        q = warp(fixed["reel"], np.linalg.inv(H))[0]
        grid.append(
            {
                "ratio": a,
                "winner": vals[0]["order"],
                "mirrored": vals[0]["mirror"],
                "fixed_order_reel": q,
                "miss_to_S2_px": np.linalg.norm(q - [373, 170]),
            }
        )
    return {
        "alternate_plan_SHWR": BOX_PLAN,
        "all_fits": scores,
        "fixed_order_stress": grid,
        "miss_to_old_J_spot": np.linalg.norm(scores[0]["reel"] - [202, 43.5]),
    }


def texture():
    # A descriptive check, never a detection threshold. Compare the same
    # horizontal image row. Measure local light/dark variation in a square
    # using pixel differences rather than absolute brightness.
    j = jpg("side-scan.jpg") @ ARR([0.25, 0.55, 0.20])
    k = jpg("multibeam.jpg") @ ARR([0.25, 0.55, 0.20])
    res = []
    for key, im, x, y in [
        ("J plan", j, 226, 77),
        ("J earlier mark", j, 202, 44),
        ("K plan", k, 364, 171),
        ("K S2", k, 373, 170),
    ]:
        for size in [7, 11, 15]:
            r = size // 2

            def score(cx, im=im, y=y, r=r):
                patch = im[y - r : y + r + 1, cx - r : cx + r + 1]
                return np.mean([np.mean(np.abs(np.diff(patch, axis=i))) for i in [0, 1]])

            def control(cx, key=key, r=r):
                # Deliberately omit the three large returns and black border.
                if key.startswith("J"):
                    return r <= cx < 132 - r or 401 + r <= cx < 600 - r
                return 176 + r <= cx < 278 - r or 392 + r <= cx < 425 - r

            controls = [score(cx) for cx in range(x % size, im.shape[1], size) if control(cx)]
            value = score(x)
            res.append(
                {
                    "label": key,
                    "xy": [x, y],
                    "size": size,
                    "roughness": value,
                    "controls": len(controls),
                    "controls_at_least_as_rough": int(sum(v >= value for v in controls)),
                }
            )
    return res


def repeat_picks():
    """Direct K-to-J pairing, separate from registration to the plan."""
    rng = np.random.default_rng(42)
    results = []
    orders = list(permutations(range(3)))
    for dj, dk in [
        (0, 0),
        (3, 0),
        (5, 0),
        (10, 0),
        (0, 3),
        (0, 5),
        (0, 10),
        (3, 3),
        (5, 5),
        (10, 10),
    ]:
        if dj == dk == 0:
            n = 1
            noise = np.zeros((1, 2, 3, 2))
        else:
            n = 2000
            noise = rng.uniform(-1, 1, (n, 2, 3, 2))
        J = ARR(J_SET["first_review"]) + noise[:, 0] * dj
        K = warp((K_PICKS + noise[:, 1] * dk).reshape(-1, 2), rectification(1)).reshape(n, 3, 2)

        def center(p):
            z = p[:, :, 0] + 1j * p[:, :, 1]
            return z - z.mean(axis=1, keepdims=True)

        y = center(J)
        x = center(K)
        rms = []
        for order in orders:
            for flip in (False, True):
                s = x[:, order]
                if flip:
                    s = s.conjugate()
                a = np.sum(y * s.conjugate(), axis=1) / np.sum(abs(s) ** 2, axis=1)
                rms.append(np.sqrt(np.mean(abs(y - s * a[:, None]) ** 2, axis=1)))
        a = np.asarray(rms)
        best = np.argmin(a, axis=0)
        middle = [orders[i // 2][1] == 1 for i in best]
        results.append(
            {
                "J_bound": dj,
                "K_bound": dk,
                "n": n,
                "K2_in_middle": sum(middle),
                "K321_no_mirror": int(sum(best == 2 * orders.index((2, 1, 0)))),
                "best_two_rms_if_unshifted": np.sort(a[:, 0])[:2] if n == 1 else None,
            }
        )
    return results


# Recheck the picked centers from the simplified outlines in the data file.
def centroids(polygons):
    out = []
    for polygon in polygons:
        p = ARR(polygon, float)
        q = np.roll(p, -1, axis=0)
        cross = p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0]
        out.append(((p + q) * cross[:, None]).sum(0) / (3 * cross.sum()))
    return ARR(out)


def additional_picks():
    from scipy.ndimage import gaussian_filter

    polys = json.loads((AN / "review-outlines.json").read_text())
    np.testing.assert_allclose(centroids(polys["plan_SHWR"]), PLAN, rtol=0, atol=0.0006)
    whole, lower = [centroids(polys["J"][k]) for k in ["full", "lower"]]
    for k, pts in [("whole", whole), ("lower", lower), ("midway", (whole + lower) / 2)]:
        np.testing.assert_allclose(pts, J_SET[k], rtol=0, atol=0.0007)
    im = jpg("side-scan.jpg").astype("f") @ ARR([0.25, 0.55, 0.2], "f")
    rows, cols = np.indices(im.shape)
    result = []
    for sigma in [0.8, 1, 1.5, 2]:
        gy, gx = np.gradient(gaussian_filter(im, sigma))
        x, y = (gaussian_filter(f * f, 6) for f in (gx, gy))
        ratio = x / (x + y)
        for cutoff in [0.32, 0.38, 0.44]:
            pts = []
            for l, r, t, b in [(140, 211, 58, 179), (207, 285, 145, 213), (316, 390, 138, 259)]:
                m = (ratio > cutoff) & (cols >= l) & (cols < r) & (rows >= t) & (rows < b)
                pts.append([cols[m].mean(), rows[m].mean()])
            runs = rank(PLAN, ARR(pts))
            result.append(
                {
                    "sigma": sigma,
                    "cutoff": cutoff,
                    "marks": pts,
                    "winner": runs[0],
                    "next_rms": runs[1]["rms"],
                }
            )
    return result


def displacements():
    # All 3**6 ways of altering the six image coordinates. Compare the
    # unweighted decisions only within each specified grid.
    from itertools import product

    noise = ARR(list(product([-9, 0, 9], repeat=6))).reshape(-1, 3, 2)
    results = []
    for factor in [0.8, 1.0, 1.2]:
        t = (ARR(J_SET["whole"]) + noise) * [factor, 1.0]
        y = t[:, :, 0] + 1j * t[:, :, 1]
        y -= y.mean(axis=1, keepdims=True)
        rms = []
        for p in permutations(range(3)):
            z = PLAN[list(p), 0] + 1j * PLAN[list(p), 1]
            for flip in (False, True):
                x = z - z.mean()
                if flip:
                    x = x.conjugate()
                a = (y * x.conjugate()).sum(axis=1) / np.sum(abs(x) ** 2)
                rms.append(np.mean(abs(y - a[:, None] * x) ** 2, axis=1))
        best = np.argmin(rms, axis=0)
        results.append(
            {
                "width_factor": factor,
                "n": len(best),
                "SHW": int(sum(best == 0)),
                "WHS_mirror": int(sum(best == 11)),
            }
        )
    return results


if __name__ == "__main__":
    doc = out(
        {
            "status": "AI analysis. No human has verified the interpretations.",
            "reel": reel(),
            "stern_curve": curve(),
            "wheelhouse": house(),
            "sonar": sonar(),
            "additional": additional_picks(),
            "displacements": displacements(),
            "alternate": signals(),
            "texture": texture(),
            "direct": repeat_picks(),
            "length": length_test(),
        }
    )
    (AN / "photo-review.json").write_text(json.dumps(doc, indent=2, allow_nan=False) + "\n")
    print("Wrote analysis/photo-review.json")
