"""Audit proposed measurements of four stills by repeating the arithmetic.

No image processing. Assumed dimensions are in inches, and coordinates
are pixels from upper left. These are scenarios, not calibrated dimensions.
"""

from math import cos, dist, hypot, radians, sqrt


def read(target, span, size, err_size, err_target, err_span, depth):
    inches = size * target / span
    sigma = inches * hypot(err_size / size, err_target / target, err_span / span, depth)
    return inches, sigma


def pair(label, left, right, depth, target_error_fraction):
    # First reproduce inverse-variance weights under independence. Then
    # keep those weights but share the depth and target components fully.
    a, u = left
    b, v = right
    w = v * v / (u * u + v * v)
    mean = w * a + (1 - w) * b
    sigma = hypot(w * u, (1 - w) * v)
    common = a * b * (depth**2 + target_error_fraction**2)
    joint = sqrt(sigma**2 + 2 * w * (1 - w) * common)
    print(
        f"{label} in feet. Single estimates {a / 12:.3f}, {b / 12:.3f}. "
        f"Mean {mean / 12:.3f}. Nominal error {sigma / 12:.3f}. Shared case {joint / 12:.3f}."
    )
    return mean


def main():
    # A. The width of a curved structure has no single guaranteed depth.
    width = 675 - 142
    pack = dist((822, 204), (892, 272))
    body = dist((805, 235), (945, 482))
    house = pair(
        "House",
        read(width, pack, 22.5, 1.5, 5, 4, 0.14),
        read(width, body, 74, 6, 5, 8, 0.14),
        0.14,
        5 / width,
    )
    for name, span in [
        ("Wall", 399),
        ("Window width", 98),
        ("Window height", 58),
        ("Post", 53),
        ("Roof", 38),
    ]:
        print(f"{name} using the same scale {span * house / width:.2f} in")
    print(
        "House, scale multiplied by 0.8 or 1.2",
        [round(x * house / 12, 2) for x in (0.8, 1.2)],
        "ft",
    )

    # G. The line labeled as the head starts at y=42 and stops at y=72.
    left = dist((292, 100), (225, 257))
    mid = dist((387, 154), (343, 276))
    right = dist((532, 130), (485, 336))
    barrel = dist((286, 185), (275, 212))
    axis = dist((264, 186), (486, 258))
    outer = (left + right) / 2
    reel = pair(
        "Reel",
        read(left, 62, 19, 2, 3, 3, 0.08),
        read(left, 30, 9.5, 0.8, 3, 2.5, 0.08),
        0.08,
        3 / left,
    )
    for y in [42, 32, 22]:
        print(
            f"Head top y={y} holding y=72 and 9.5 in fixed gives {9.5 * left / (72 - y) / 12:.2f} ft"
        )
    print(
        f"Divider relative to outer average {mid / outer:.4f}, "
        f"to each end {mid / left:.4f}, {mid / right:.4f}"
    )
    print(
        f"Divider {mid / outer * reel / 12:.2f} ft, barrel {barrel / left * reel:.2f} in"
    )
    for angle in [0, 30, 45]:
        print(
            f"Reel length for {angle} degrees {axis / outer * reel / cos(radians(angle)) / 12:.2f} ft"
        )

    # H. Both distance correction and growth are unknown.
    thick = dist((395, 82), (387, 102))
    for factor in (1, 1.15):
        coarse = thick * 9.5 / 47 * factor
        print(
            f"Curved object for depth x{factor}, inches. "
            f"Visible {coarse:.2f}, less 1.5 {coarse - 1.5:.2f}, less 2 {coarse - 2:.2f}"
        )
    print(f"Vertical mark with same assumptions {125 * 9.5 / 47 * 1.15 / 12:.2f} ft")

    # E. Similar apparent spans almost reproduce the supplied reference length.
    tank = dist((368, 200), (485, 134))
    for label, pixels, error in [
        ("Opening", dist((578, 330), (648, 215)), 4),
        ("Band", dist((518, 385), (542, 360)), 3),
    ]:
        inches, nominal = read(pixels, tank, 26, 1.5, error, 4, 0.10)
        print(
            f"{label} {pixels:.2f} px vs {tank:.2f} px. Conditional {inches:.2f} in, "
            f"nominal error {nominal:.2f} in"
        )


if __name__ == "__main__":
    main()
