"""Project Salvage | an interpretive model in feet, no measured lines plan.
Tested on Blender 5.3. Use --factory-startup in a NEW background session.
See README for evidence limits and options. No network or external assets.
"""

import argparse
import random
import sys
from math import atan2, cos, exp, hypot, pi, radians, sin, sqrt
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector

args = argparse.ArgumentParser()
args.add_argument("--mode", choices=("55", "65", "site"), required=True)
args.add_argument("--out", default="build")
args.add_argument("--width", type=int, default=1420)
args.add_argument("--samples", type=int, default=12)
args.add_argument("--views", default="hero")
args.add_argument("--save", action="store_true")
args.add_argument("--quick", action="store_true")
args.add_argument("--turn", type=int, default=0)
args.add_argument("--dry", action="store_true")
args.add_argument("--start", type=int, default=0)
args.add_argument("--end", type=int, default=0)
opt = args.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Use Blender in a fresh background session with no file open.")
if opt.width < 320 or opt.width > 8192 or not 1 <= opt.samples <= 1024:
    raise ValueError("Use widths 320-8192 and 1-1024 samples.")
out = Path(opt.out).resolve()
out.mkdir(parents=True, exist_ok=True)
site = opt.mode == "site"
ex = 10 if opt.mode == "65" else 0
rng = random.Random(1709)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = (
    "Stellwagen • "
    + ("Separated remains" if site else opt.mode + " ft possibility")
    + " • AI interpretation"
)
scene.unit_settings.system = "IMPERIAL"
scene.unit_settings.scale_length = 0.3048
scene.unit_settings.length_unit = "FEET"
scene.unit_settings.mass_unit = "POUNDS"
scene["status"] = (
    "AI illustration. No human verification or identity. Dimensions and poses illustrative."
)
scene["version"] = "1.0"
scene["case"] = "https://titaniumshovel.github.io/project-salvage/"
scene["drawing"] = (
    "https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_unid_trawl_mooring.pdf#page=2"
)
scene["setup"] = (
    "1 Blender unit equals one foot. X increases aft. In the site scene north is positive Y."
)
scene["material_note"] = (
    "The color combination is documented. Paint boundaries, wear, marine growth and underwater light are interpretive."
)
parent = None
groups = {}


def group(name):
    global collection
    if name not in groups:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
        groups[name] = c
    collection = groups[name]


def link(name, data):
    ob = bpy.data.objects.new(name, data)
    collection.objects.link(ob)
    ob.parent = parent
    return ob


def part(name, origin=(0, 0, 0), turn=0, note="Illustrative"):
    global parent
    parent = None
    group(name)
    root = link(name, None)
    root.location = origin
    root.rotation_euler.z = radians(turn)
    root.empty_display_size = 0.9
    root.empty_display_type = "PLAIN_AXES"
    root["basis"] = note
    parent = root
    return root


def color(code):
    def srgb(c):
        x = c / 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4

    return tuple(srgb(x) for x in bytes.fromhex(code)) + (1,)


def shader(
    name, base, rough=0.5, metal=0, stops=None, frequency=1, relief=0, glow=None
):
    mat = bpy.data.materials.new(name)
    if not mat.node_tree:
        mat.use_nodes = True
    mat.diffuse_color = color(base)
    mat.metallic = metal
    mat.roughness = rough
    nodes = mat.node_tree.nodes
    join = mat.node_tree.links.new
    p = nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = color(base)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    if glow:
        p.inputs["Emission Color"].default_value = color(glow[0])
        p.inputs["Emission Strength"].default_value = glow[1]
    if stops or relief:
        coord = nodes.new("ShaderNodeTexCoord")
        coord.location = (-950, 0)

        def noise(rate, y):
            n = nodes.new("ShaderNodeTexNoise")
            n.location = (-735, y)
            n.inputs["Scale"].default_value = rate
            n.inputs["Detail"].default_value = 5
            n.inputs["Roughness"].default_value = 0.69
            join(coord.outputs["Object"], n.inputs["Vector"])
            return n

        if stops:
            f = noise(frequency, 220)
            ramp = nodes.new("ShaderNodeValToRGB")
            ramp.location = (-420, 200)
            c = ramp.color_ramp
            c.elements.remove(c.elements[1])
            for j, (position, tone) in enumerate(stops):
                e = c.elements.new(position) if j else c.elements[0]
                e.position = position
                e.color = color(tone)
            join(f.outputs["Fac"], ramp.inputs[0])
            join(ramp.outputs[0], p.inputs["Base Color"])
        if relief:
            f = noise(9 if site else 13, -190)
            b = nodes.new("ShaderNodeBump")
            b.location = (-400, -175)
            b.inputs["Strength"].default_value = 0.48
            b.inputs["Distance"].default_value = relief
            join(f.outputs["Fac"], b.inputs["Height"])
            join(b.outputs["Normal"], p.inputs["Normal"])
    return mat


def coat(name, base, dark, light, metal=0.12):
    return shader(
        name,
        base,
        0.37,
        metal,
        [(0.24, dark), (0.51, base), (0.78, light)],
        0.65,
        0.006,
    )


shell = coat("01 • Powder blue enamel", "65ACCA", "3C7D9B", "8BC5D5")
chalk = coat("02 • Warm white paint", "F2EBD4", "C7C7BB", "FFFBF4")
deep = coat("03 • Sheer stripe, indigo", "183E51", "0F273B", "2C5F72")
red = coat("04 • Bottom paint, oxide", "A94530", "742E26", "CA6547", 0.05)
dred = coat("05 • Dark oxide", "6F3025", "4D241D", "954031")
ochre = coat("06 • Workboat ochre", "DF9539", "AD5E2C", "E9B84E")
steel = shader("07 • Galvanised steel", "7E9497", 0.35, 0.72)
silver = shader("08 • Satin nickel", "C6CECA", 0.26, 0.82)
metal = shader("09 • Blackened steel", "273A40", 0.39, 0.52)
bronze = shader("10 • Aged bronze", "AB7643", 0.36, 0.7)
gold = shader("11 • Brass rims", "D1A052", 0.28, 0.75)
rope = shader("12 • Tarred hemp", "B29261", 0.8, 0.02)
line = shader("13 • Wire and stay", "2D3838", 0.45, 0.62)
wood = coat("14 • Oiled teak", "996132", "65391D", "D59453", 0)
deck = coat("15 • Non-slip deck", "5F817D", "486861", "7D9891", 0.04)
glass = shader("16 • Marine glass", "183D48", 0.13, 0.28)
pg = glass.node_tree.nodes.get("Principled BSDF")
pg.inputs["Coat Weight"].default_value = 0.5
pg.inputs["Transmission Weight"].default_value = 0.38
pg.inputs["IOR"].default_value = 1.45
rubber = shader("17 • Rubber", "1E2629", 0.68)
orange = shader("18 • Float orange", "EB592A", 0.31, 0.03)
meshgreen = shader("19 • Trawl twine", "255F55", 0.82, 0.01)
twine = shader("20 • Old green twine", "709D83", 0.78)
jade = shader("21 • Starboard lens", "118451", 0.22, 0.1, glow=("009F5B", 0.3))
ruby = shader("22 • Port lens", "D82F1E", 0.26, 0.1, glow=("E0311A", 0.3))
opal = shader("23 • Opal lens", "F0ECE1", 0.23, 0.09, glow=("FBD590", 0.22))
dark = shader("24 • Voids", "0A1720", 0.87)
crust = shader(
    "31 • Encrusted steel",
    "60756B",
    0.87,
    0.05,
    [
        (0.23, "202F30"),
        (0.34, "3C4F4C"),
        (0.42, "66442E"),
        (0.48, "706955"),
        (0.55, "778470"),
        (0.59, "859480"),
        (0.617, "99AA9A"),
        (0.675, "A7AC83"),
        (0.72, "DBC6A1"),
    ],
    0.94,
    0.16,
)
oxide = shader(
    "32 • Exposed iron",
    "704935",
    0.8,
    0.08,
    [
        (0.26, "253638"),
        (0.39, "493326"),
        (0.5, "744225"),
        (0.56, "8C5932"),
        (0.65, "976745"),
        (0.72, "B8AA86"),
    ],
    2.4,
    0.13,
)
oldpaint = shader(
    "33 • Traces of blue",
    "51868B",
    0.85,
    0.1,
    [
        (0.18, "87442F"),
        (0.4, "664432"),
        (0.43, "716140"),
        (0.49, "585646"),
        (0.52, "5D6E66"),
        (0.60, "63909B"),
        (0.64, "97AFA9"),
        (0.7, "A9AA90"),
    ],
    1.1,
    0.17,
)
dead = shader(
    "34 • Interior iron",
    "29433D",
    0.87,
    0.12,
    [
        (0.3, "132621"),
        (0.44, "334B41"),
        (0.57, "485144"),
        (0.62, "694E28"),
        (0.7, "94826A"),
    ],
    1.3,
    0.11,
)
patina = shader(
    "35 • Patinated bronze",
    "467564",
    0.81,
    0.29,
    [
        (0.34, "204542"),
        (0.44, "315945"),
        (0.55, "476D58"),
        (0.59, "798C69"),
        (0.7, "976730"),
    ],
    2.2,
    0.055,
)
sand = shader(
    "36 • Rippled sand",
    "788976",
    0.93,
    0,
    [(0.18, "465E56"), (0.37, "5A7969"), (0.55, "83927B"), (0.73, "A4A88B")],
    0.11,
    0.08,
)
growths = [
    shader("37 • Growth " + str(k + 1), h, 0.78)
    for k, h in enumerate(
        (
            "D5C391",
            "AAAF91",
            "809573",
            "8B6345",
            "4D674D",
            "D98040",
            "E5D1A9",
            "8BA284",
            "839E91",
        )
    )
]
paper = shader("40 • Studio floor", "CAD7D6", 0.85)
sea = crust


def mat(m):
    if not site:
        return m
    return {
        chalk: crust,
        shell: oldpaint,
        steel: crust,
        bronze: patina,
        gold: patina,
        silver: patina,
        metal: oxide,
        red: oxide,
        wood: dead,
        deck: dead,
        deep: oxide,
        rubber: dead,
        ochre: oxide,
        line: dead,
        rope: dead,
    }.get(m, m)


def mesh(name, verts, faces, m, smooth=False, bevel=0, closed=False):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    if closed:
        bm = bmesh.new()
        bm.from_mesh(data)
        bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.00001)
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        bm.to_mesh(data)
        bm.free()
    data.materials.append(mat(m))
    ob = link(name, data)
    if smooth:
        data.polygons.foreach_set("use_smooth", [True] * len(data.polygons))
    if bevel:
        mod = ob.modifiers.new("Eased steel edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        mod.limit_method = "ANGLE"
        mod.harden_normals = True
        norm = ob.modifiers.new("Face normals", "WEIGHTED_NORMAL")
        norm.keep_sharp = True
    return ob


def box(name, center, dims, m, bevel=0.02, rot=(0, 0, 0)):
    a, b, c = [v / 2 for v in dims]
    vs = [
        (x * a, y * b, z * c)
        for z in (-1, 1)
        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))
    ]
    fs = [(3, 2, 1, 0), (4, 5, 6, 7)] + [
        (i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)
    ]
    ob = mesh(name, vs, fs, m, False, min(min(dims) * 0.445, bevel))
    ob.location = center
    ob.rotation_euler = rot
    return ob


def band(name, rings, m, loop=False, cap=False, smooth=False, bevel=0, closed=False):
    n = len(rings[0])
    assert n > 1 and all(len(r) == n for r in rings)
    verts = [v for r in rings for v in r]
    fs = []
    for j in range(len(rings) - 1):
        for i in range(n if loop else n - 1):
            a = j * n + i
            b = j * n + (i + 1) % n
            fs.append((a, b, b + n, a + n))
    if cap:
        fs.extend(
            [tuple(range(n - 1, -1, -1)), tuple(range(len(verts) - n, len(verts)))]
        )
    return mesh(name, verts, fs, m, smooth, bevel, closed or cap)


def path(name, coords, r, m, loop=False, smooth=False, res=2):
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = r
    c.bevel_resolution = res
    c.use_fill_caps = True
    if smooth:
        sp = c.splines.new("BEZIER")
        sp.bezier_points.add(len(coords) - 1)
        for p, co in zip(sp.bezier_points, coords):
            p.co = co
            p.handle_left_type = p.handle_right_type = "AUTO"
        sp.resolution_u = 6
    else:
        sp = c.splines.new("POLY")
        sp.points.add(len(coords) - 1)
        sp.points.foreach_set("co", [t for co in coords for t in (*co, 1)])
    sp.use_cyclic_u = loop
    c.materials.append(mat(m))
    return link(name, c)


def rod(name, a, b, r, m, n=14, r2=None):
    if r2 is None:
        r2 = r
    d = Vector(b) - Vector(a)
    h = d.length / 2
    if h < 1e-5:
        return
    rings = [
        [(R * cos(i * 2 * pi / n), R * sin(i * 2 * pi / n), k * h) for i in range(n)]
        for R, k in ((r, -1), (r2, 1))
    ]
    ob = band(name, rings, m, True, True, False)
    for p in list(ob.data.polygons)[:n]:
        p.use_smooth = True
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = d.to_track_quat("Z", "Y")
    ob.location = (Vector(a) + Vector(b)) / 2
    return ob


def ball(name, p, dims, m, n=16, rot=(0, 0, 0)):
    a, b, c = dims
    rings = []
    for j in range(n // 2 + 1):
        e = -pi / 2 + pi * max(0.0005, min(0.9995, 2 * j / n))
        rings.append(
            [
                (
                    a * cos(e) * cos(2 * pi * i / n),
                    b * cos(e) * sin(2 * pi * i / n),
                    c * sin(e),
                )
                for i in range(n)
            ]
        )
    ob = band(name, rings, m, True, True, True)
    ob.location = p
    ob.rotation_euler = rot
    return ob


def ring(name, p, axis, r, t, m, n=36):
    ax = Vector(axis).normalized()
    v = ax.orthogonal().normalized()
    w = ax.cross(v)
    return path(
        name,
        [
            Vector(p) + r * (v * cos(2 * pi * i / n) + w * sin(2 * pi * i / n))
            for i in range(n)
        ],
        t,
        m,
        True,
    )


def rect(w, h, r, n=8):
    a = w / 2
    b = h / 2
    return [
        (
            u * (a - r) + r * cos(pi / 2 * (j + i / n)),
            v * (b - r) + r * sin(pi / 2 * (j + i / n)),
        )
        for j, (u, v) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)])
        for i in range(n + 1)
    ]


def beam(name, a, b, w, h, m):
    d = Vector(b) - Vector(a)
    ob = box(name, (Vector(a) + Vector(b)) / 2, (w, h, d.length), m, min(w, h) * 0.12)
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = d.to_track_quat("Z", "Y")
    return ob


def interp(points, x):
    if x <= points[0][0]:
        return points[0][1]
    if x >= points[-1][0]:
        return points[-1][1]
    for i in range(len(points) - 1):
        u, s = points[i]
        v, t = points[i + 1]
        if u <= x <= v:
            h, k = points[max(0, i - 1)]
            j, l = points[min(i + 2, len(points) - 1)]
            q = (x - u) / (v - u)
            return (
                s * (2 * q**3 - 3 * q * q + 1)
                + (v - u) * (t - k) / (v - h) * (q**3 - 2 * q * q + q)
                + t * (-2 * q**3 + 3 * q * q)
                + (v - u) * (l - s) / (j - u) * (q**3 - q * q)
            )


def X(u):
    return u + ex * (max(0, min(1, (u + 1) / 7)) - 0.5)


def sequence(start, stop, n):
    return [start + (stop - start) * i / n for i in range(n + 1)]


# Station surfaces. The only difference between the two cases is a parallel
# insertion between the pilothouse and after deck. No fitted vessel lines.
def beam_at(u):
    return interp(
        [
            (-27.5, 0),
            (-25, 2.43),
            (-22, 4.78),
            (-18, 7.04),
            (-12, 8.63),
            (-6, 9.34),
            (-1, 9.5),
            (6, 9.5),
            (13, 9.43),
            (20, 9.18),
            (25, 8.81),
            (27.5, 8.12),
        ],
        u,
    )


def deck_z(u):
    return interp(
        [
            (-27.5, 6.38),
            (-20, 5.21),
            (-10, 4.04),
            (-1, 3.42),
            (6, 3.42),
            (14, 3.42),
            (24, 3.55),
            (27.5, 3.69),
        ],
        u,
    )


def bulwark(u):
    return interp(
        [
            (-27.5, 2.65),
            (-18, 2.45),
            (-10, 2.05),
            (-1, 1.96),
            (6, 1.96),
            (19, 2.02),
            (27.5, 2.22),
        ],
        u,
    )


def skin(u, k, side=1, expand=0):
    # k = 0 at keel, 4 is the waterline, 8 is deck height and 12 top rail
    w = beam_at(u)
    bow = max(0, (-u - 9) / 18.5) ** 2.5
    end = max((u - 12) / 15.5, 0) ** 1.6
    z = deck_z(u)
    kg = interp(
        [
            (-27.5, -4.38),
            (-23, -5.35),
            (-12, -5.9),
            (0, -6.14),
            (9, -5.78),
            (17, -4.35),
            (23, -1.53),
            (27.5, -0.87),
        ],
        u,
    )
    chine = min(-0.33, kg * 0.55)
    trim = max(0, (u - 22) / 5.5)
    props = [
        (0, kg, 4.86, 1.28),
        (0.47, kg * 0.88, 4.53, 1.16),
        (0.805, chine, 3.65, 0.77),
        (0.931, 0.56 * chine, 3.08, 0.47),
        (0.984, 0, 2.51, 0.31),
        (0.989, 0.30, 2.445, 0.27),
        (0.992, 0.55, 2.38, 0.26),
        (0.998, z * 0.63, 1.61, 0.14),
        (1, z, 0.91, 0.02),
        (0.997, z + 0.19, 0.84, 0.02),
        (0.987, z + bulwark(u) - 0.57, 0.18, 0),
        (0.986, z + bulwark(u) - 0.35, 0.10, 0),
        (0.98, z + bulwark(u), 0, 0),
    ]
    f, d, rake, stern = props[k]
    v = f * w * (1 - bow**1.1 * max(0, 4 - k) * 0.105)
    return (
        X(u) + rake * bow - stern * end - 0.60 * trim**4 * f**2,
        side * (v + expand),
        d,
    )


def stern_line(k, stretch=0):
    a, y, z = skin(27.5, k)
    return [(a + 0.60 * (1 - t * t) + stretch, t * y, z) for t in sequence(-1, 1, 30)]


layers = [dred, red, red, red, deep, chalk, shell, shell, shell, shell, chalk, deep]


def make_hull():
    part(
        "01  ·  Hull and paint",
        note="Steel hull, reported light blue and white. Profile, bottom, seams, marks and stern form assumed.",
    )
    stations = sequence(-27.5, 27.5, 110)
    for k, m in enumerate(layers):
        for side in (-1, 1):
            strips = [[skin(u, i, side) for u in stations] for i in (k, k + 1)]
            if side > 0:
                strips.reverse()
            band("Sheer strake %02d" % k, strips, m, smooth=True)
        band("After plating", [stern_line(k), stern_line(k + 1)], m, smooth=True)
    for s in (-1, 1):
        rail = [skin(u, 12, s, 0.012) for u in stations]
        path("Gunwale • wood cap", rail, 0.129, wood)
        path(
            "Bulwark • top bead",
            [skin(u, 11, s, 0.025) for u in stations],
            0.056,
            chalk,
        )
        path(
            "Guard • dark rubber", [skin(u, 8, s, 0.02) for u in stations], 0.159, deep
        )
        path(
            "Guard • steel face", [skin(u, 8, s, 0.145) for u in stations], 0.049, steel
        )
        path(
            "Lower bilge rub rail",
            [skin(u, 7, s, 0.014) for u in stations if -21 <= u <= 26],
            0.056,
            shell,
        )
        for u in (-16, -10, -4, 2, 8, 14, 20, 25):
            path(
                "Plate butt seam",
                [skin(u, k, s, 0.01) for k in range(1, 11)],
                0.012,
                shell if u < 22 else steel,
            )
        for u in (-16, -10, -4, 0, 5, 8, 12, 16, 20, 24):
            a, y, z = skin(u, 8, s)
            ang = s * atan2(beam_at(u + 0.6) - beam_at(u - 0.6), 1.2)
            box(
                "Freeing port",
                (a, y + s * 0.006, z + 0.38),
                (1.46, 0.055, 0.29),
                dark,
                0.026,
                (0, 0, ang),
            )
            for dd in (-0.44, 0, 0.44):
                box(
                    "Scupper bar",
                    (a + dd, y + s * 0.037 + ang * dd, z + 0.38),
                    (0.048, 0.077, 0.34),
                    steel,
                    0.01,
                )
        for i in range(22 + ex // 2):
            u = -24.2 + i * 49 / (21 + ex // 2)
            a, y, z = skin(u, 8, s)
            h = bulwark(u)
            box(
                "Inside bulwark frame",
                (a, y - s * 0.39, z + h * 0.49),
                (0.12, 0.27, h * 0.96),
                chalk,
                0.018,
            )
        # Painted bulwark return and steel ceiling.
        band(
            "Bulwark inner face",
            [[skin(u, k, s, -0.095) for u in stations[1:]] for k in (8, 12)],
            chalk,
            smooth=True,
        )
        band(
            "Bulwark cap",
            [[skin(u, 12, s, r) for u in stations[1:]] for r in (-0.19, 0.045)],
            wood,
        )
    path("Stem", [skin(-27.5, k) for k in range(4, 13)], 0.125, deep)
    path("Stern chafe rail", stern_line(8, 0.04), 0.17, deep)
    path("Transom caprail", stern_line(12), 0.13, wood)
    path("Continuous keel", [skin(u, 0) for u in stations if u <= 20], 0.19, dred)
    strips = []
    for u in stations:
        a, y, z = skin(u, 8)
        end = max(0, (u - 22) / 5.5)
        strips.append(
            [
                (a + 0.59 * end**4 * (1 - t * t), y * t, z + 0.12 * (1 - t * t))
                for t in sequence(-1, 1, 24)
            ]
        )
    band("Cambered working deck", strips[::-1], deck, smooth=True)
    for u in (-24, -21, -18, -15, -12, -9, -6, -3, -1, 3, 6, 9, 12, 15, 18, 21, 24):
        a, y, z = skin(u, 8)
        path(
            "Deck plate seam",
            [
                (a, t * y, z + 0.12 * (1 - t * t) + 0.008)
                for t in sequence(-0.98, 0.98, 16)
            ],
            0.013,
            steel,
        )


def face(name, start, end, height, hole=None):
    # Watertight wall panel with a real opening. Interior and reveal are separate.
    a, b = Vector((*start, 0)), Vector((*end, 0))
    tangent = (b - a).normalized()
    normal = Vector((tangent.y, -tangent.x, 0))
    mid = (a + b) / 2
    w = (a - b).length

    def wall(u, z, d=0):
        p = mid + tangent * u + normal * d
        s = 1 - 0.006 * z
        return (p.x * s, p.y * s, z)

    if not hole:
        outer = [(w / 2, height), (-w / 2, height), (-w / 2, 0), (w / 2, 0)]
        band(
            name,
            [[wall(x, z, d) for x, z in outer] for d in (-0.12, 0)],
            chalk,
            True,
            True,
        )
        return
    size, h, corner, z0, style = hole
    outer = rect(w, height, 0.0008, 8)
    # Follow the rectangular outside to the corresponding rounded inside corners.
    inner = rect(size, h, corner)
    outer_uv = [(x, z + height / 2) for x, z in outer]
    left = [wall(x, z) for x, z in outer_uv]
    right = [wall(x, z + z0) for x, z in inner]
    reveal = [wall(x, z + z0, -0.14) for x, z in inner]
    inside = [wall(x, z, -0.14) for x, z in outer_uv]
    ob = band(name, [left, right, reveal, inside, left], chalk, True, closed=True)
    if not site:
        for wid, rad, dep, col in (
            (0.16, 0.080, 0.015, deep),
            (0.068, 0.055, 0.058, gold),
        ):
            path(
                style + " • frame",
                [
                    wall(x, z + z0, dep)
                    for x, z in rect(size + wid, h + wid, corner + wid / 2)
                ],
                rad,
                col,
                True,
            )
        if style != "Entry":
            band(
                "Recessed glazing",
                [reveal, [wall(x, z + z0, -0.065) for x, z in inner]],
                glass,
                True,
                True,
            )
            if style == "Front":
                path(
                    "Wiper arm",
                    [wall(0.28, -0.65 + z0, 0.115), wall(-0.21, 0.36 + z0, 0.125)],
                    0.025,
                    metal,
                )
                path(
                    "Rubber blade",
                    [wall(-0.43, z0 - 0.21, 0.128), wall(-0.11, z0 + 0.58, 0.13)],
                    0.034,
                    rubber,
                )
        for i, (x, z) in enumerate(rect(size + 0.19, h + 0.19, corner + 0.082, 2)):
            if i % 3 == 1:
                continue
            p = Vector(wall(x, z0 + z, 0.105))
            rod("Window dog", p, p + normal * 0.043, 0.035, bronze, 8)
    else:
        path(
            "Exposed return",
            [wall(x, z + z0, 0.004) for x, z in inner],
            0.055,
            oxide,
            True,
        )
        for i in range(15):
            x, z = rng.choice(inner)
            flower(wall(x, z + z0, 0.035), rng.uniform(0.03, 0.137))
    return ob


def cap(name, outline, z, t, m, sz=1, bevel=0.03):
    return band(
        name,
        [[(x * sz, y * sz, h) for x, y in outline] for h in (z, z + t)],
        m,
        True,
        True,
        False,
        bevel,
    )


def wheelhouse(origin=(0, 0, 0), turn=0):
    root = part(
        ("01  ·  Upright wheelhouse" if site else "02  ·  Pilothouse and openings"),
        origin,
        turn,
        "A / B forward aperture grouping, C stern opening. Width, wall height, true count and side arrangement are assumptions.",
    )
    # The two central windows and narrower flanking views match the apparent pattern.
    footprint = [
        (-5.33, -2.90),
        (-5.25, -3.24),
        (-3.975, -5.28),
        (-3.22, -5.48),
        (-0.17, -5.48),
        (2.19, -5.48),
        (4.64, -5.48),
        (5.15, -4.99),
        (5.15, -2.05),
        (5.15, 2.05),
        (5.15, 4.99),
        (4.64, 5.48),
        (2.19, 5.48),
        (-0.17, 5.48),
        (-3.22, 5.48),
        (-3.975, 5.28),
        (-5.25, 3.24),
        (-5.33, 2.90),
        (-5.33, 0),
    ]
    height = 8.25
    for i, v in enumerate(footprint):
        hole = None
        if i in (17, 18):
            hole = (1.68, 1.13, 0.182, 6.49, "Front")
        if i in (1, 15):
            hole = (1.26, 1.06, 0.192, 6.49, "Quarter")
        if i in (3, 13):
            hole = (1.91, 1.33, 0.25, 6.49, "Side")
        if i in (5, 11) and not site:
            hole = (1.03, 1.03, 0.51, 5.72, "Portlight")
        if i in (7, 9) and not site:
            hole = (1.7, 1.32, 0.24, 6.49, "Aft")
        if i == 8:
            hole = (2.74, 4.87, 1.33, 3.78, "Entry")
        face(
            "Wall %02d • " % i + (hole[-1] if hole else "Panel"),
            v,
            footprint[(i + 1) % len(footprint)],
            height,
            hole,
        )
    cap("Sole", footprint, 0.05, 0.12, wood, 0.986)
    cap("Lower coaming", footprint, 0.12, 0.28, deep, 1.014, 0.07)
    cap("Roof return", footprint, height - 0.09, 0.22, chalk, 0.963, 0.06)
    cap("Roof rim", footprint, height + 0.095, 0.16, deep, 0.998, 0.06)
    cap("Crowned roof", footprint, height + 0.21, 0.09, chalk, 0.971, 0.035)
    path(
        "Triangular roof fitting",
        [(-4.95, -0.57, 8.52), (-4.97, 0, 9.44), (-4.95, 0.57, 8.52)],
        0.102,
        steel,
    )
    path("Base rail", [(-4.95, -0.68, 8.55), (-4.95, 0.68, 8.55)], 0.094, metal)
    if not site:
        for side in (-1, 1):
            for h in (3.89, 7.65):
                path(
                    "House grab rail",
                    [(a, side * 5.56, h) for a in (-3.21, 4.52)],
                    0.058,
                    steel,
                )
                for a in (-3.21, -0.5, 2.4, 4.52):
                    rod(
                        "Standoff",
                        (a, side * 5.22, h),
                        (a, side * 5.56, h),
                        0.046,
                        steel,
                    )
            box(
                "Light screen",
                (-2.78, side * 5.02, 8.78),
                (1.22, 0.124, 0.57),
                deep,
                0.035,
            )
            box(
                "Running light shelf",
                (-2.78, side * 5.31, 8.57),
                (1.36, 0.72, 0.095),
                metal,
            )
            p = (-2.88, side * 5.38)
            for k, l, r, m in (
                (8.6, 8.71, 0.29, bronze),
                (8.71, 9.04, 0.235, ruby if side == -1 else jade),
                (9.04, 9.13, 0.285, metal),
            ):
                rod("Navigation light", (*p, k), (*p, l), r, m, 20)
            for z in (2.2, 4.3, 5.9):
                rod(
                    "Door hinge",
                    (5.25, side * 1.57, z),
                    (5.25, side * 1.57, z + 0.22),
                    0.072,
                    bronze,
                )
        # Hatch, grab rails, horn, search lamp and generic aerials are conjectural.
        box("Roof hatch surround", (2.55, 0, 8.62), (2.7, 2.18, 0.22), deep, 0.085)
        box("Hatch lid", (2.55, 0, 8.78), (2.61, 2.09, 0.15), chalk, 0.065)
        path(
            "Hatch lift",
            [
                (2.98, -0.48, 8.82),
                (2.98, -0.48, 9),
                (2.98, 0.48, 9),
                (2.98, 0.48, 8.82),
            ],
            0.042,
            metal,
        )
        for s in (-1, 1):
            path(
                "Roof handhold",
                [
                    (-2, s * 4.06, 8.51),
                    (-2, s * 4.06, 9.02),
                    (3.75, s * 4.06, 9.02),
                    (3.75, s * 4.06, 8.51),
                ],
                0.054,
                steel,
            )
            rod(
                "Top post", (0.93, s * 4.06, 8.51), (0.93, s * 4.06, 9.02), 0.051, steel
            )
            rod("Insulator", (4, s * 3.79, 8.53), (4, s * 3.79, 9.17), 0.089, metal)
            rod(
                "Whip",
                (4, s * 3.79, 9.17),
                (4.71, s * 3.92, 15.5 + s * 0.81),
                0.035,
                chalk,
                10,
                0.012,
            )
        rod("Whistle support", (-3.5, 1.71, 8.54), (-3.5, 1.71, 9.16), 0.068, metal)
        rod(
            "Air horn",
            (-2.83, 1.71, 9.12),
            (-4.34, 1.71, 9.12),
            0.083,
            bronze,
            18,
            0.287,
        )
        rod("Bell", (-4.34, 1.71, 9.12), (-4.365, 1.71, 9.12), 0.249, dark)
        rod("Search lamp post", (-3.4, -2, 8.47), (-3.4, -2, 9.47), 0.12, metal)
        rod("Lamp", (-3.11, -2, 9.65), (-3.99, -2, 9.65), 0.39, deep, 28, 0.48)
        rod("Lens", (-3.99, -2, 9.65), (-4.025, -2, 9.65), 0.394, opal, 28)
        ring("Bezel", (-4.02, -2, 9.65), (1, 0, 0), 0.413, 0.056, bronze)
        for s in (-1, 1):
            cy = s * 5.56
            ring("Life ring", (2.89, cy, 3.66), (0, 1, 0), 1.01, 0.206, orange, 56)
            ring("Grab line", (2.89, cy, 3.66), (0, 1, 0), 1.32, 0.043, rope, 48)
            for j in range(4):
                a = j * pi / 2 + pi / 4
                path(
                    "Ring binding",
                    [
                        (2.89 + 1.01 * cos(a + d), cy, 3.66 + 1.01 * sin(a + d))
                        for d in sequence(-0.195, 0.195, 9)
                    ],
                    0.218,
                    chalk,
                )
                rod(
                    "Ring tie",
                    (2.89 + 1.16 * cos(a), cy, 3.66 + 1.16 * sin(a)),
                    (2.89 + 1.32 * cos(a), cy, 3.66 + 1.32 * sin(a)),
                    0.054,
                    rope,
                )
    else:
        for j in range(492):
            a = rng.randrange(len(footprint))
            t = rng.random()
            p = Vector(footprint[a]).lerp(
                Vector(footprint[(a + 1) % len(footprint)]), t
            )
            z = rng.uniform(0.14, 5.69)
            if a == 8 and abs(p.y) < 1.45 and z > 1.21:
                continue
            flower((*p * (1 - 0.006 * z), z), rng.uniform(0.022, 0.098))
        for j in range(142):
            flower(
                (rng.uniform(-4.18, 4.39), rng.uniform(-4.12, 4.12), 8.53),
                rng.uniform(0.04, 0.17),
            )
    group("01b · Helm and controls" if site else "02b · Helm and controls")
    if site:
        lamp = bpy.data.lights.new("Interior visibility • simulated lamp", "AREA")
        lamp.energy = 467
        lamp.color = (0.72, 0.96, 0.86)
        lamp.size = 3
        ob = link("Illumination for detail", lamp)
        ob.location = (2.95, -1.51, 6.4)
        ob.rotation_euler = (
            (Vector((-2, 0.7, 4)) - ob.location).to_track_quat("-Z", "Y").to_euler()
        )
        ob.hide_render = True
        ob.hide_viewport = True
    box("Helm console", (-3.47, 0, 2.22), (2.27, 6.06, 3.86), deck, 0.145)
    box("Chart top", (-3.47, 0, 4.17), (2.37, 6.22, 0.14), wood, 0.06)
    rod("Wheel spindle", (-2.62, 0, 3.75), (-1.34, 0, 3.75), 0.185, bronze, 22)
    if site:
        path(
            "Partial wheel • illustrative loss",
            [
                (-1.59, 1.4 * cos(a), 3.75 + 1.4 * sin(a))
                for a in sequence(2.96, 7.94, 42)
            ],
            0.118,
            wood,
        )
        for i in range(102):
            a = rng.uniform(2.96, 7.94)
            flower(
                (-1.487, 1.41 * cos(a), 3.75 + 1.41 * sin(a)), rng.uniform(0.032, 0.096)
            )
        for i in range(92):
            flower(
                (-2.24, rng.uniform(-2.94, 2.94), rng.uniform(3.49, 4.34)),
                rng.uniform(0.066, 0.15),
            )
        for j in range(39):
            flower(
                (-2.22, rng.uniform(1.77, 2.71), rng.uniform(4.21, 4.79)),
                rng.uniform(0.067, 0.14),
            )
        growth()
    else:
        ring("Wheel rim", (-1.59, 0, 3.75), (1, 0, 0), 1.4, 0.113, wood)
        ring("Inner brass ring", (-1.53, 0, 3.75), (1, 0, 0), 1.29, 0.034, gold)
    for j in range(8):
        if site and j == 3:
            continue
        a = j * pi / 4
        pt = lambda r: (-1.59, r * cos(a), 3.75 + r * sin(a))
        rod("Spoke", pt(0.16), pt(1.78), 0.068, wood)
        rod("Handle", pt(1.46), pt(1.79), 0.105, wood)
        ball("Grip end", pt(1.79), (0.101,) * 3, wood, 10)
    box("Control housing", (-2.62, 2.22, 4.57), (0.86, 0.84, 0.75), silver, 0.21)
    for s in (-1, 1):
        y = 2.22 + s * 0.41
        p = (-2.92 + s * 0.32, y, 5.57)
        rod("Lever", (-2.6, y, 4.63), p, 0.057, bronze)
        ball("Control knob", p, (0.154,) * 3, red if s < 0 else metal)
    if not site:
        box("Instrument", (-3.5, -1.76, 4.76), (1.19, 1.74, 0.94), metal, 0.07)
        box("Display", (-2.87, -1.76, 4.76), (0.08, 1.25, 0.62), glass)
    return root


def profile(name, points, t, m, bev=0.025):
    return band(
        name,
        [[(X(x), y, z) for x, z in points] for y in (-t / 2, t / 2)],
        m,
        True,
        True,
        False,
        bev,
    )


def stern_gear():
    part(
        "03  ·  Underbody, hypothetical propeller and rudder",
        note="The guide reports a skeg, bent shaft and missing propeller. Propeller, rudder and all underwater lines shown here are a possible configuration.",
    )
    profile(
        "Skeg",
        [
            (10, -5.3),
            (15, -3.8),
            (19, -2.29),
            (21.04, -1.4),
            (21.08, -4.45),
            (20, -5.7),
            (17.05, -6.24),
            (10, -6.26),
        ],
        0.72,
        red,
        0.07,
    )
    profile(
        "Heel shoe",
        [(16.87, -6.03), (20.2, -6.04), (25.57, -5.95), (25.48, -6.33), (16.69, -6.33)],
        0.47,
        dred,
        0.05,
    )
    rod("Shaft housing", (X(16), 0, -3.7), (X(21.5), 0, -3.7), 0.66, dred, 24, 0.38)
    rod("Shaft", (X(21.5), 0, -3.7), (X(23.28), 0, -3.7), 0.156, steel, 24)
    rod(
        "Propeller hub",
        (X(22.55), 0, -3.7),
        (X(23.65), 0, -3.7),
        0.425,
        bronze,
        32,
        0.28,
    )
    ball("Propeller cap", (X(23.63), 0, -3.7), (0.31, 0.285, 0.285), bronze)
    for j in range(4):
        angle = j * pi / 2 + pi * 0.12
        sections = []
        for t in sequence(0, 0.999, 18):
            a = angle + 0.57 * t * t
            r = 0.305 + 1.7 * t
            w = (0.174 + 0.597 * t**0.7) * sqrt(1 - t**4)
            pitch = 0.91 - 0.5 * t
            section = []
            for th in sequence(0, pi * 2, 24)[:-1]:
                f = w * cos(th)
                forward = f * sin(pitch) + sin(th) * (0.09 - 0.062 * t)
                side = f * cos(pitch)
                section.append(
                    (
                        X(23.01) + forward + 0.23 * t,
                        cos(a) * r - side * sin(a),
                        -3.7 + sin(a) * r + side * cos(a),
                    )
                )
            sections.append(section)
        band("Bronze blade", sections, bronze, True, True, True)
    rod("Rudder stock", (X(25.17), 0, -6.08), (X(25.17), 0, -0.76), 0.173, metal, 22)
    profile(
        "Steering blade",
        [(24.89, -1.47), (27.09, -1.25), (27.22, -5.69), (25.0, -5.75)],
        0.24,
        red,
        0.08,
    )
    for z in (-1.59, -3.61, -5.55):
        rod(
            "Rudder band",
            (X(25.17), 0, z - 0.095),
            (X(25.17), 0, z + 0.095),
            0.24,
            dred,
        )
    for s in (-1, 1):
        vs = []
        for u in sequence(-14.5, 13, 20):
            a, y, z = skin(u, 2, s)
            d = max(0, min(1, (u + 14.5) / 2, (13 - u) / 2))
            vs.append([(a, y, z), (a, y + 0.38 * d * s, z - 0.46 * d)])
        ob = band("Bilge keel", vs, dred)
        ob.modifiers.new("Rolled steel", "SOLIDIFY").thickness = 0.065


def winch(name, origin, width, radius, angle=0, net=False):
    reel = "Net" in name
    part(
        name,
        origin,
        angle,
        "G / video 02:49–02:54. Two bays and smaller middle plate. A generic split reel, with illustrative proportions."
        if reel
        else "Hoisting equipment is conjectural.",
    )
    r = radius
    half = width / 2
    axle = 0.181 * r
    ends = [-half, 0, half]
    rod("Hollow barrel", (0, -half, 0), (0, half, 0), axle, steel, 40)
    for j, y in enumerate(ends):
        f = 1 if j != 1 else 0.704
        t = 0.148 if j != 1 else 0.104
        rod(
            "Outer plate" if j != 1 else "Divider",
            (0, y - t / 2, 0),
            (0, y + t / 2, 0),
            f * r,
            shell if reel else ochre,
            64,
        )
        ring(
            "Rolled plate edge",
            (0, y, 0),
            (0, 1, 0),
            r * f,
            0.073 if site else 0.063,
            steel,
            64,
        )
        for v in (-1, 1):
            rod(
                "Reinforcing boss",
                (0, y, 0),
                (0, y + v * 0.165, 0),
                axle * 1.35,
                metal,
                24,
            )
        if site:
            for k in range(83 if j != 1 else 51):
                a = rng.random() * 2 * pi
                flower(
                    (f * r * cos(a), y + rng.uniform(-0.07, 0.07), f * r * sin(a)),
                    rng.uniform(0.03, 0.128),
                )
    if site:
        for y in ends:
            for i in range(93):
                v = rng.uniform(0.01, 0.95) * r * (0.7 if y == 0 else 1)
                a = rng.uniform(0, pi * 2)
                flower(
                    (v * sin(a), y + 0.072 * rng.choice([-1, 1]), v * cos(a)),
                    rng.uniform(0.022, 0.085),
                )
        for j in range(121):
            a = rng.uniform(0, 2 * pi)
            flower(
                (axle * cos(a), rng.uniform(-half, half), axle * sin(a)),
                rng.uniform(0.022, 0.133),
            )
        return
    for s in (-1, 1):
        y = s * (half + 0.37)
        rod("Journal", (0, s * half, 0), (0, y + 0.37 * s, 0), 0.15 * r, steel, 24)
        rod(
            "Journal cap",
            (0, y + s * 0.33, 0),
            (0, y + 0.44 * s, 0),
            0.195 * r,
            deep,
            24,
        )
        for v in (-1, 1):
            beam(
                "Reel cradle",
                (0, y, 0.09),
                (v * r * 0.8, y, -origin[2] + 3.75),
                0.34,
                0.34,
                deep,
            )
        box("Base strut", (0, y, -origin[2] + 3.79), (1.86 * r, 0.57, 0.22), deep)
        box("Carrier", (0, y, 0), (0.89, 0.43, 0.74), steel, 0.094)
        for a in sequence(0, 2 * pi, 8)[:-1]:
            z, x = r * 0.337 * sin(a), r * 0.337 * cos(a)
            rod(
                "Hub bolt",
                (x, s * (half + 0.055), z),
                (x, s * (half + 0.138), z),
                0.056,
                silver,
                6,
            )
        # Two wound bays. A few hand-laid turns show the direction of the line.
        rw = r * (0.54 if s > 0 else 0.62)
        a1, a2 = 0.125 * s, (half - 0.155) * s
        rod("Wound gear", (0, a1, 0), (0, a2, 0), rw, meshgreen if net else metal, 48)
        q = 31 if net else 19
        for j, y0 in enumerate(sequence(a1, a2, q)):
            ring(
                "Turn",
                (0, y0, 0),
                (0, 1, 0),
                rw + rng.uniform(-0.018, 0.028),
                0.058 if net else 0.043,
                (twine if j % 3 == 0 else meshgreen) if net else steel,
                24,
            )
        if net:
            for j in range(16):
                pts = []
                for k in sequence(0, 1, 36):
                    a = k * 2 * pi + 2 * pi * j / 16
                    pts.append(
                        ((rw + 0.06) * cos(a), a1 + (a2 - a1) * k, (rw + 0.06) * sin(a))
                    )
                path("Net strands", pts, 0.023, twine)
    rod(
        "Hydraulic motor",
        (0, -half - 0.47, 0),
        (0, -half - 0.94, 0),
        0.21 * r,
        deep,
        20,
    )
    path(
        "Hydraulic hose",
        [
            (0, -half - 0.78, 0.23),
            (0.33, -half - 0.95, 0.57),
            (0.69, -half - 0.96, -0.3),
            (1, -half - 0.74, -origin[2] + 3.7),
        ],
        0.06,
        rubber,
        smooth=True,
    )


def cleat(x, y, z, s=0.9):
    box("Bitt footing", (x, y, z), (s * 1.85, s * 0.65, s * 0.14), deep)
    for d in (-0.46, 0.46):
        rod(
            "Bollard",
            (x + d * s, y, z),
            (x + d * s, y, z + 0.81 * s),
            0.187 * s,
            metal,
            16,
        )
        rod(
            "Bollard head",
            (x + d * s, y, z + 0.74 * s),
            (x + d * s, y, z + 0.85 * s),
            0.246 * s,
            steel,
        )
    rod(
        "Crosspiece",
        (x - s * 0.99, y, z + 0.54 * s),
        (x + s * 0.99, y, z + 0.54 * s),
        0.094 * s,
        metal,
    )


def foredeck():
    part(
        "04  ·  Foredeck and accommodations",
        note="Forward house on a low coaming, illustrative ports, anchor, rails and deck machinery.",
    )
    c = X(-10.85)
    outline = [
        (-5.74, -3.28),
        (-3.51, -5.71),
        (5.76, -5.71),
        (5.76, 5.71),
        (-3.51, 5.71),
        (-5.74, 3.28),
    ]
    cap("Underhouse", [(u + c, v) for u, v in outline], 3.42, 2.13, chalk, 1, 0.107)
    cap("Raised sill", [(u + c, v) for u, v in outline], 5.35, 0.21, deep, 1, 0.07)
    for j in range(5):
        box(
            "Aft steps",
            (c + 7.58 - 0.395 * j, 0, 3.77 + 0.418 * j),
            (0.53, 3.28, 0.19),
            wood,
            0.04,
        )
    for s in (-1, 1):
        beam(
            "Ladder stringer",
            (c + 7.76, s * 1.58, 3.58),
            (c + 5.78, s * 1.58, 5.58),
            0.19,
            0.19,
            deep,
        )
        path(
            "Handhold",
            [
                (c + 7.59, s * 1.66, 3.75),
                (c + 7.59, s * 1.66, 6.29),
                (c + 5.5, s * 1.66, 8.39),
                (c + 5.2, s * 1.66, 8.39),
            ],
            0.071,
            steel,
        )
        starts = sequence(-26.96, -16.72, 6)

        def pin(u, h):
            x, y, z = skin(u, 12, s, -0.14)
            return x, y, z + h

        for u in starts:
            rod("Bow rail stanchion", pin(u, 0), pin(u, 1.8), 0.053, steel)
        for k in (0.85, 1.79):
            path(
                "Bow rail",
                [pin(u, k) for u in sequence(-26.97, -16.72, 32)],
                0.059 if k > 1 else 0.038,
                steel,
            )
        cleat(X(-18), s * 5.81, deck_z(-18) + 0.074)
        cleat(X(-4.1), s * 7.92, deck_z(-4.1) + 0.04, 0.82)
        cleat(X(24.2), s * 7.1, deck_z(24.2) + 0.08)
        # Elliptical hawse rims and fairleads.
        a, y, z = skin(-23, 8, s, 0.02)
        normal = Vector((-0.59, 0.806 * s, 0))
        o = Vector((a, y, z - 0.24))
        rod("Hawse opening", o - normal * 0.13, o + normal * 0.19, 0.439, dark, 32)
        ring("Hawse pipe", o + normal * 0.21, normal, 0.46, 0.087, steel)
        for u in (-21.2, -12.5, 6.42, 20.5, 25):
            a, y, z = skin(u, 12, s)
            rz = atan2((beam_at(u + 0.15) - beam_at(u - 0.15)) * s, 0.3)
            box(
                "Fairlead chock",
                (a, y, z + 0.24),
                (1.16, 0.43, 0.34),
                metal,
                0.117,
                (0, 0, rz),
            )
            box(
                "Fairlead mouth",
                (a, y, z + 0.26),
                (0.72, 0.46, 0.17),
                dark,
                0.064,
                (0, 0, rz),
            )
    for h in (0.85, 1.79):
        path(
            "Forecastle rail",
            [
                pin(-26.96, h),
                (X(-27.29), 0, 9.03 + h),
                (pin(-26.96, h)[0], -pin(-26.96, h)[1], pin(-26.96, h)[2]),
            ],
            0.061,
            steel,
        )
    box("Windlass foundation", (X(-21.07), 0, 5.56), (3.18, 3.89, 0.32), deep, 0.08)
    rod("Windlass", (X(-21.07), -2.29, 6.51), (X(-21.07), 2.29, 6.51), 0.337, steel)
    for s in (-1, 1):
        for y in (1, 1.61, 2.14):
            rod(
                "Windlass flange",
                (X(-21.07), s * y, 6.51),
                (X(-21.07), s * (y + 0.17), 6.51),
                0.632,
                metal,
                24,
            )
        box(
            "Windlass cheeks",
            (X(-21.07), 0.74 * s, 6.2),
            (1.89, 0.31, 1.29),
            shell,
            0.12,
        )
        for j in range(16):
            p = (
                X(-21.46) - 0.148 * j,
                s * (1.32 + 0.029 * j),
                6.81 - 0.57 * sin(pi * j / 15),
            )
            ring("Anchor chain link", p, (0, j % 2, 1 - j % 2), 0.122, 0.039, metal, 10)
    cleat(X(-24.27), 0, 6.04, 1.24)
    # Streamlined anchor set in the near side pipe.
    a, y, z = skin(-23, 8, -1, 0.10)
    p = (a - 0.46, y - 0.44, z - 2.06)
    rod("Anchor shank", (a - 0.009, y - 0.009, z - 0.062), p, 0.155, metal)
    t = Vector((0.81, -0.59, 0))
    for s in (-1, 1):
        v = Vector(p) + t * 1.05 * s + Vector((0, 0, 0.23))
        beam("Anchor arm", p, v, 0.3, 0.23, metal)
        rod("Fluke", v, v + Vector((0.11, 0.11, 0.78)), 0.276, metal, 5, 0.039)


def pulley(p, r=0.384):
    x, y, z = p
    rod("Running block", (x, y - 0.124, z), (x, y + 0.124, z), r, metal, 20)
    for s in (-1, 1):
        rod("Pin", (x, y, z), (x, y + s * 0.185, z), 0.125, bronze)
        beam(
            "Cheek",
            (x, y + s * 0.133, z - 0.23),
            (x, y + s * 0.133, z + 0.48),
            0.104,
            0.136,
            steel,
        )


def rigging():
    part(
        "05  ·  Mast, boom and running gear",
        note="Generic western-rig arrangement, based on period illustrations. None of these exact fittings is established.",
    )
    m = X(-1.61)
    t = X(15.55)
    rod("Mast step", (m, 0, 3.48), (m, 0, 6), 0.578, deep, 24)
    rod("Mast", (m, 0, 5.66), (m + 0.94, 0, 30.52), 0.445, ochre, 32, 0.212)

    def mx(z):
        return m + 0.94 * (z - 5.66) / 24.86

    for z in (7, 10.7, 14.83, 17.21, 20.52, 24.55, 27.93, 30.52):
        a = 0.232 + 0.235 * (30.52 - z) / 24
        rod(
            "Mast collar",
            (mx(z), 0, z - 0.132),
            (mx(z), 0, z + 0.12),
            a + 0.046,
            deep,
            22,
        )
    for z, span in ((21.08, 6.64), (27.0, 3.42)):
        rod("Spreader", (mx(z), -span, z), (mx(z), span, z), 0.117, chalk)
        for s in (-1, 1):
            rod(
                "Spreader brace",
                (mx(z - 0.86), 0, z - 0.86),
                (mx(z), s * span * 0.68, z),
                0.061,
                steel,
            )
            path(
                "Shroud",
                [
                    (mx(z + 3), 0, z + 3),
                    (mx(z), s * span, z),
                    (X(-3.94), s * 8.36, 4.01),
                ],
                0.033,
                line,
            )
    for s in (-1, 1):
        path(
            "Forward stay",
            [(mx(29.87), 0, 29.87), (X(-22.69), s * 3.3, 7.93)],
            0.035,
            line,
        )
        path(
            "Back stay",
            [(mx(27.02), s * 2.72, 27.02), (X(10.7), s * 8.78, 5.43)],
            0.03,
            line,
        )
        rod(
            "Turnbuckle",
            (X(10.7), s * 8.78, 5.43),
            (X(10.7) - 0.775, s * 8.47, 6.66),
            0.076,
            steel,
        )
        for z in (22.8, 23.87):
            rod(
                "Signal light base",
                (mx(z), 0, z),
                (mx(z) - 0.69, s * 0.33, z),
                0.06,
                metal,
            )
            rod(
                "Signal light",
                (mx(z) - 0.69, s * 0.33, z),
                (mx(z) - 0.69, s * 0.33, z + 0.363),
                0.181,
                opal if z < 23 else jade,
                18,
            )
    for k in range(13):
        z = 8.3 + k * 1.156
        s = (-1) ** k
        rod("Mast rung", (mx(z), 0, z), (mx(z), s * 1.04, z), 0.055, steel)
    rod("Masthead light", (mx(30.52), 0, 30.58), (mx(30.52), 0, 31.08), 0.186, opal, 22)
    rod("Rod antenna", (mx(30.52), 0, 31), (mx(30.52), 0, 34.6), 0.039, metal, 8, 0.015)
    # A single boom stepped behind the wheelhouse, no outriggers inferred.
    heel = (mx(10.68) + 0.16, 0, 10.68)
    head = (t, 0, 22.42)
    rod(
        "Gooseneck", (heel[0], -0.592, heel[2]), (heel[0], 0.592, heel[2]), 0.305, metal
    )
    rod("Lifting boom", heel, head, 0.319, ochre, 24, 0.204)
    d = Vector(head) - Vector(heel)
    for a in (0.067, 0.51, 0.931, 0.988):
        b = Vector(heel) + a * d
        rod(
            "Boom collar",
            b - d.normalized() * 0.12,
            b + d.normalized() * 0.12,
            0.38 - 0.113 * a,
            deep,
        )
    for s in (-1, 1):
        path(
            "Topping lift",
            [(mx(29.86), s * 0.28, 29.86), (t - 0.38, s * 0.21, 22.31)],
            0.042,
            line,
        )
        path(
            "Boom guy",
            [(t - 0.54, s * 0.11, 22.12), (X(15), s * 8.71, 5.07)],
            0.029,
            line,
        )
    pulley((t, 0, 21.86))
    path(
        "Hauling fall",
        [
            (mx(9.92), 0, 9.91),
            (t - 0.05, 0.04, 21.73),
            (t + 0.31, 0.04, 13.51),
            (t - 0.32, 0.04, 13.51),
            (t - 0.33, 0, 21.79),
        ],
        0.042,
        rope,
    )
    pulley((t, 0, 13.41))
    path(
        "Boat hook",
        [(t, 0, 13.32), (t, 0, 12.8), (t + 0.44, 0, 12.41), (t + 0.82, 0, 12.78)],
        0.082,
        metal,
        smooth=True,
    )
    group("05b · Stack and vents")
    a = X(-3.69)
    box("Engine casing", (a, 4.38, 4.25), (3.03, 3.31, 1.61), chalk, 0.135)
    rod("Exhaust trunk", (a, 4.38, 5), (a + 0.452, 4.38, 15.39), 0.793, deep, 32, 0.64)
    rod(
        "Stack band",
        (a + 0.37, 4.38, 13.44),
        (a + 0.413, 4.38, 14.46),
        0.696,
        chalk,
        32,
    )
    rod("Uptake", (a + 0.45, 4.38, 15.38), (a + 0.59, 4.38, 16.51), 0.413, metal, 28)
    rod(
        "Weather lip",
        (a + 0.59, 4.38, 16.49),
        (a + 1.21, 4.38, 16.89),
        0.413,
        metal,
        28,
    )
    for s in (-1, 1):
        a = X(-4.13)
        y = s * 6.36
        rod("Cowl trunk", (a, y, 3.69), (a, y, 7.25), 0.311, chalk, 20)
        path(
            "Cowl bend",
            [
                (a, y, 7.25),
                (a + 0.067, y, 7.545),
                (a + 0.314, y, 7.78),
                (a + 0.6, y, 7.79),
            ],
            0.309,
            chalk,
            smooth=True,
        )
        rod(
            "Cowl lip",
            (a + 0.374, y, 7.79),
            (a + 1.19, y, 7.79),
            0.32,
            chalk,
            24,
            0.552,
        )
        rod("Cowl inlet", (a + 1.19, y, 7.79), (a + 1.217, y, 7.79), 0.491, dred, 22)
        ring("Painted lip", (a + 1.19, y, 7.79), (1, 0, 0), 0.542, 0.041, chalk)
    group("05c · Radar and radio, illustrative only")
    a = X(-11.14)
    rod("Radar stand", (a, 0, 14.03), (a, 0, 16.06), 0.201, steel, 24)
    box("Motor", (a, 0, 16.12), (0.98, 1.37, 0.67), deep, 0.093)
    box("Scanner", (a, 0, 16.69), (0.518, 5.34, 0.45), chalk, 0.067)
    box("Scanner inset", (a - 0.275, 0, 16.71), (0.044, 4.68, 0.16), silver)
    for s in (-1, 1):
        rod("Bracket", (a, 0, 15.53), (a + 1.17, s * 0.74, 13.98), 0.095, metal)


def intact():
    make_hull()
    stern_gear()
    wheelhouse((X(-10.85), 0, 5.45))
    foredeck()
    rigging()
    work_deck()
    winch("06  ·  Net reel and cradles", (X(22.28), 0, 6.43), 7.1, 2.47, 0, True)
    winch("07  ·  Trawl winch", (X(2.61), 0, 5.37), 6.69, 1.59)


def work_deck():
    part(
        "08  ·  Working deck",
        note="Typical gear for comparison. Positions, hatches, floats, frames and cables are proposed.",
    )
    for s in (-1, 1):
        x = X(23.12)
        y = s * 7.04
        z = 13.6
        # Stern towing posts and braces. Leads pass outside the two-bay reel.
        box("Gallows foot", (x, y, 3.87), (1.51, 1.37, 0.33), deep, 0.12)
        beam("Aft gallows", (x, y, 3.88), (x + 0.45, s * 7.7, z), 0.51, 0.57, ochre)
        beam(
            "Knee",
            (X(17.61), s * 7.83, 3.67),
            (x + 0.31, s * 7.61, z - 1.47),
            0.29,
            0.37,
            ochre,
        )
        beam(
            "Bracing strut",
            (X(25.96), s * 6.82, 3.83),
            (x + 0.27, s * 7.29, z - 3.41),
            0.28,
            0.31,
            ochre,
        )
        box("Towing head", (x + 0.43, s * 7.69, z), (0.88, 0.79, 0.37), deep, 0.062)
        rod("Pin", (x + 0.42, s * 7.7, z), (x + 0.42, s * 7.7, z + 0.48), 0.125, metal)
        pulley((x + 0.43, s * 6.94, z - 0.83), 0.546)
        rod(
            "Outboard carrier",
            (x + 0.43, s * 7.86, z - 0.17),
            (x + 0.43, s * 6.46, z - 0.17),
            0.165,
            steel,
        )
        path(
            "Trawl warp",
            [
                (X(2.61), s * 2.79, 6.19),
                (X(11.08), s * 5.23, 8.36),
                (x + 0.43, s * 6.94, z - 0.39),
                (x + 0.94, s * 6.94, z - 1.08),
                (X(26.32), s * 6.82, 7.32),
            ],
            0.044,
            metal,
        )
        # An illustrative pair of doors hung inboard of the transom.
        a = X(26.32)
        b = s * 5.81
        box("Trawl door", (a, b, 6.22), (0.21, 4.21, 2.53), wood, 0.078, (0, 0.124, 0))
        for h in (-0.83, -0.41, 0, 0.41, 0.83):
            box(
                "Door slat",
                (a + 0.158 + 0.124 * h, b, 6.22 + h),
                (0.077, 4.04, 0.375),
                wood,
                0.027,
            )
        for h in (-1.15, 1.15):
            box(
                "Shoe",
                (a + 0.07 + 0.124 * h, b, 6.22 + h),
                (0.38, 4.29, 0.204),
                metal,
                0.026,
            )
        for v in (-1.58, 0, 1.58):
            box(
                "Door strap",
                (a + 0.206, b + v, 6.22),
                (0.09, 0.18, 2.26),
                metal,
                0.014,
                (0, 0.124, 0),
            )
            for h in (-0.95, 0.97):
                rod(
                    "Stud",
                    (a + 0.21 + 0.124 * h, b + v, 6.22 + h),
                    (a + 0.31 + 0.124 * h, b + v, 6.22 + h),
                    0.059,
                    bronze,
                    8,
                )
        path(
            "Bridle",
            [
                (a + 0.36, b - 1.36, 7.08),
                (a + 0.88, b, 7.61),
                (a + 0.36, b + 1.36, 7.08),
            ],
            0.055,
            metal,
        )
    # Hatch coamings. The extra deck area remains unassigned.
    for h, w in ((X(10.68), 6.46), (X(16.71), 3.03)):
        d = 6.84
        box("Raised coaming", (h, 0, 3.86), (w, d, 0.703), deep, 0.096)
        box("Hatch lid", (h, 0, 4.26), (w + 0.18, d + 0.14, 0.24), shell, 0.073)
        for v in sequence(-d * 0.39, d * 0.39, 5):
            box("Hatch batten", (h, v, 4.412), (w - 0.28, 0.109, 0.067), steel, 0.02)
        for s in (-1, 1):
            for t in (-1, 1):
                a = h + s * (w * 0.5 - 0.29)
                box("Dog", (a, t * d * 0.497, 4.26), (0.207, 0.35, 0.37), metal)
    a = X(27.25)
    rod("Stern roller", (a, -3.34, 6.03), (a, 3.34, 6.03), 0.27, steel, 28)
    for s in (-1, 1):
        box("Roller cap", (a, s * 3.459, 5.934), (0.65, 0.26, 0.69), deep, 0.072)
    for j in range(4):
        x = X(14.29) + 1.14 * j
        y = -6.61
        ball(
            "Net float", (x, y, 4.146), (0.55, 0.55, 0.56), orange if j != 1 else ochre
        )
        ring("Float lashing", (x, y, 4.146), (1, 0, 0), 0.54, 0.052, rope)
    for i in range(2):
        x = X(9.42) + 2.6 * i
        for j in range(10):
            r = 0.502 + 0.11 * (j % 5)
            ring(
                "Laid rope",
                (x, -5.38, 3.664 + 0.116 * (j // 5)),
                (0, 0, 1),
                r,
                0.065,
                rope,
                32,
            )
    for s in (-1, 1):
        for u in (-6.2, 12.58):
            a, y, z = skin(u, 8, s)

            def fp(v, h):
                return a + v, y + s * 0.41, z + h

            ring("Rubbing tyre", fp(0, 0.01), (0, 1, 0), 0.917, 0.242, rubber, 44)
            for r in (0.922, 1.047):
                ring("Tyre sidewall", (a, y + s * 0.633, z), (0, 1, 0), r, 0.021, metal)
            for t in (-1, 1):
                path(
                    "Lashing",
                    [
                        (a + t * 0.71, y - s * 0.32, z + 1.61),
                        (a + t * 0.71, y, z + 2.12),
                        fp(0.55 * t, 1),
                        fp(0.42 * t, 0.67),
                    ],
                    0.048,
                    rope,
                )


# The site is a separate scene. Center marks in the plan are illustrative.
def at(u, v, z):
    return (u - 774) / 13, (648 - v) / 13, z


HOUSE = at(232, 1099, -0.49)
STERN = at(935, 220, 0)
MID = at(605, 514.5, 0)
REEL = at(1325, 610.5, 2.18)
FIELDS = at(251, 783, 0)
clusters = []


def flower(pt, rad):
    x, y, z = pt
    k = rng.choice([0, 1, 1, 2, 3, 3, 4, 5, 6, 6, 7, 8])
    clusters.append(((x, y, z), rad, k))
    for j in range(rng.randint(2, 6)):
        a = rng.random() * pi * 2
        p = (x + rad * cos(a), y + rad * sin(a), z + rad * rng.uniform(-0.81, 0.89))
        clusters.append(
            (p, rad * rng.uniform(0.21, 0.87), rng.choice([k, k, k, (k + 1) % 9]))
        )


def growth():
    # Merge surface growth for efficient editing and rendering.
    if not clusters:
        return
    vv = []
    ff = []
    ids = []
    for (x, y, z), r, k in clusters:
        first = len(vv)
        h = r * rng.uniform(0.63, 1.6)
        n = 7
        for j in range(5):
            a = -pi / 2 + 0.019 + (pi - 0.038) * j / 4
            for i in range(n):
                t = pi * 2 * (i + 0.32 * (j % 2)) / n
                s = rng.uniform(0.89, 1.18) * r * cos(a)
                vv.append((x + s * cos(t), y + s * sin(t), z + h * sin(a)))
                if j:
                    u = first + j * n + i
                    v = first + j * n + (i + 1) % n
                    ff.append((u - n, v - n, v, u))
                    ids.append(k)
    ob = mesh("Colonies • simulated distribution", vv, ff, growths[0], True)
    for m in growths[1:]:
        ob.data.materials.append(m)
    ob.data.polygons.foreach_set("material_index", ids)
    clusters.clear()


def seaweed(p, h):
    x, y, z = p
    for j in range(rng.randint(2, 5)):
        r = rng.uniform(0.035, 0.095)
        a = rng.random() * pi * 2
        t = h * rng.uniform(0.61, 1.15)
        mid = (x + 0.103 * cos(a), y + 0.118 * sin(a), z + t * 0.47)
        end = (x + 0.27 * cos(a) + 0.11, y + 0.27 * sin(a), z + t)
        m = rng.choice([growths[1], growths[5], growths[6], growths[0]])
        path("Finger sponge", [p, mid, end], r, m, smooth=True, res=1)
        ball("Tip", end, (r, r, r), m, 8)


def broken_stern():
    # Half submerged, stern edge west. Fabricate an uneven break forward of the skeg.
    part(
        "03  ·  Overturned stern",
        add(STERN, (0, 0, -1.29)),
        -7,
        "Guide, part 3. Flipped, propeller absent, one shaft bent toward the reel. Extent of burial, course of shaft, shape and break are interpretive.",
    )

    def inv(p):
        x, y, z = p
        return (20.31 - x, y, 4.36 - z + 0.034 * y)

    def sp(u, k, s):
        a, y, z = skin(u, k, s)
        delta = max(0, (16.3 - u) / 3.33)
        a += delta * (0.41 * cos(y * 2.15) + 0.53 * sin(k * 3.04 + s) + 0.096 * y)
        z += delta * (0.28 * cos(1.4 * y) + 0.117 * sin(k * 8))
        return inv((a, y, z))

    for s in (-1, 1):
        marks = sequence(13.05, 27.5, 49)
        for ka, kb, m in [
            (0, 2, crust),
            (2, 4, crust),
            (4, 8, oldpaint),
            (8, 12, oldpaint),
        ]:
            ob = band(
                "Curving stern plates",
                [[sp(u, k, s) for u in marks] for k in range(ka, kb + 1)],
                m,
                smooth=True,
            )
            ob.modifiers.new("Plate return", "SOLIDIFY").thickness = 0.107
        for k in (1, 2, 4, 7, 8):
            path(
                "Wasted seam",
                [sp(u, k, s) for u in marks],
                0.057 if k != 8 else 0.174,
                oxide if k == 2 else crust,
            )
        for j in range(7):
            u = 14.47 + j * 2.09
            path(
                "Frame",
                [
                    (x, y * 0.945, z - 0.185)
                    for x, y, z in (sp(u, k, s) for k in range(11))
                ],
                0.124,
                dead,
            )
        for j in range(212):
            u = rng.uniform(13.15, 27.43)
            k = rng.randint(0, 7)
            pt = Vector(sp(u, k, s)).lerp(Vector(sp(u, k + 1, s)), rng.random())
            flower(pt, rng.uniform(0.079, 0.25))
        path("Fracture", [sp(13.05, k, s) for k in range(12)], 0.127, oxide)
    ob = band(
        "Stern face",
        [[inv(p) for p in stern_line(k)] for k in range(13)],
        oldpaint,
        smooth=True,
    )
    ob.modifiers.new("Plate", "SOLIDIFY").thickness = 0.1
    for k in (3, 7, 8):
        path("Seam", [inv(p) for p in stern_line(k)], 0.096, oxide)
    # Only the photographed/remnant gear is portrayed here.
    profile(
        "Skeg remnant",
        [
            (7.3, 9.51),
            (1.4, 6.37),
            (-0.51, 6.01),
            (-0.46, 8.65),
            (1.64, 10.11),
            (5.45, 10.45),
            (7.54, 10.56),
        ],
        0.61,
        crust,
        0.104,
    )
    path(
        "Keel flange",
        [(7.49, 0, 10.54), (4, 0, 10.45), (1.6, 0, 10.2), (-0.43, 0, 8.79)],
        0.175,
        oxide,
        smooth=True,
    )
    rod("Shaft tunnel", (2.32, 0.02, 8.1), (-0.84, 0, 8.17), 0.578, crust, 24, 0.431)
    arch = [
        (-0.68, 0, 8.17),
        (-1.58, 0.04, 8.24),
        (-2.26, -0.36, 8.28),
        (-2.66, -1.73, 8.08),
        (-2.16, -3.34, 7.39),
        (-0.76, -5.13, 6.46),
        (1.27, -6.79, 5.32),
        (3.19, -8.73, 3.82),
    ]
    path("Pulled shaft • path hypothetical", arch, 0.208, oxide, smooth=True, res=4)
    for p, q in zip(arch, arch[1:]):
        for j in range(6):
            flower(Vector(p).lerp(Vector(q), rng.random()), rng.uniform(0.08, 0.24))
    rod("Rudder post", (-4.75, 0, 5.12), (-4.75, 0.13, 8.83), 0.256, oxide, 16)
    for j in range(9):
        ring(
            "Rope around post",
            (-4.75, 0.106, 7.82 + j * 0.108),
            (0.04, 0, 1),
            0.288 + 0.056 * rng.random(),
            0.076,
            rope,
            16,
        )
    path(
        "Discarded line",
        [
            (-4.72, 0.28, 8.29),
            (-5.12, 1, 7.03),
            (-5.25, 1.14, 5.64),
            (-5.14, 1.22, 5.36),
            (-3.85, 1.44, 5.81),
        ],
        0.069,
        rope,
        smooth=True,
    )
    for j in range(12):
        flower((-4.75, 0.09, 8.74), rng.uniform(0.13, 0.322))
    growth()


def hull_remains():
    part(
        "02  ·  Partially buried hull",
        MID,
        73,
        "Guide, part 2. Exposed strip of shell plate with stringers. Opening and broken edges suggested by E and film. No inference of total length.",
    )

    def point(u, v):
        k = abs(u / 14) ** 7
        return (
            u + k * (0.38 * sin(v * 5) + 0.74 * cos(v * 1.42)) + 0.075 * v,
            v + 0.43 * sin(0.22 * u) - 0.096 * (u + 2) ** 2 / 15,
            0.76
            - 0.034 * (u + 2)
            - 0.079 * v
            - 0.033 * (v + 1.28) ** 2
            + 0.123 * sin(0.45 * u)
            + 0.12 * k * cos(v * 1.8),
        )

    def sheet(name, s, t, left, right):
        n = max(6, round((t - s) * 2))
        rows = [
            [
                point(u, v)
                for v in sequence(left, right, max(5, round(2 * (right - left))))
            ]
            for u in sequence(s, t, n)
        ]
        o = band(name, rows, oldpaint, smooth=True)
        o.modifiers.new("Shell", "SOLIDIFY").thickness = 0.091

    sheet("Lower skin", -14, 14, -7.4, -3.78)
    sheet("Upper skin", -14, 14, -1.19, 6.78)
    sheet("Edge", -14, -6.33, -3.78, -1.19)
    sheet("Edge", -2.85, 14, -3.78, -1.19)
    outside = [point(u - 4.59, v - 2.485) for u, v in rect(3.48, 2.59, 0.03)]
    inside = [point(u - 4.59, v - 2.485) for u, v in rect(2.43, 1.39, 0.68)]
    rim = [(x, y, z + 0.118) for x, y, z in inside]
    deepedge = [(x, y, z - 0.74) for x, y, z in inside]
    band("Opening, position speculative", [outside, inside, rim, deepedge], crust, True)
    path("Opening side", rim, 0.072, oxide, True)
    for v in (-5.04, -0.22, 3.15):
        pp = [point(u, v) for u in sequence(-14.29, 14.19, 63)]
        pp2 = [(x, y - 0.095, z + 0.45 + 0.2 * sin(0.4 * x + v)) for x, y, z in pp]
        o = band("Longitudinal rib", [pp, pp2], oxide)
        o.modifiers.new("L section", "SOLIDIFY").thickness = 0.091
        path("Flange", pp2, 0.132, crust)
        for j in range(31):
            flower(rng.choice(pp2), rng.uniform(0.053, 0.194))
    for j in range(242):
        u, v = rng.uniform(-14, 14), rng.uniform(-6, 4.83)
        if -6 < u < -3 and -3.8 < v < -1.2:
            continue
        flower(point(u, v), rng.uniform(0.056, 0.177))
    for u in (-11.3, -2, 6.2, 12.3):
        path("Plate edge", [point(u, v) for v in sequence(-6.7, 5.8, 21)], 0.048, oxide)
    for u in (-13.3, 12.65):
        for v in (-5, -1):
            seaweed(point(u, v), 0.49)
    growth()


def debris():
    part(
        "04  ·  Scattered plating and debris",
        FIELDS,
        -14,
        "Guide, part 4. Only the general arrangement is suggested. The shapes are artistic placeholders.",
    )
    for j in range(13):
        a, b = rng.uniform(-4.1, 4.1), rng.uniform(-4, 3)
        t = rng.uniform(0, 2 * pi)
        pts = []
        for k in range(7):
            p = t + k * 2 * pi / 7
            r = rng.uniform(0.7, 2.12)
            pts.append(
                (
                    a + r * cos(p),
                    b + r * sin(p) * 0.63,
                    0.27 + 0.19 * sin(p + 0.41 * j) + 0.24 * rng.random(),
                )
            )
        ob = mesh("Torn scrap", pts, [tuple(range(7))], crust if j % 2 else oxide)
        ob.modifiers.new("Plate", "SOLIDIFY").thickness = 0.13
        for p in pts:
            flower(p, 0.087)
    path(
        "Bent stock",
        [(-5, 2.2, 0), (-4.8, -2.1, 0.45), (-5, -3.44, 0.38), (-4.85, -5.32, 0.14)],
        0.176,
        crust,
    )
    growth()


def bottom():
    part(
        "80  ·  Seabed",
        note="Schematic ripple field. No bathymetric elevations or burial depths measured.",
    )

    def wave(x, y):
        u = (
            x
            + 0.23 * y
            + 0.41 * sin(0.49 * y + 0.076 * x)
            + 0.16 * cos(0.64 * x - y * 0.19)
        )
        # A shallow pocket of sediment around the lower wall. Assumed.
        radius = hypot(x - HOUSE[0], y - HOUSE[1])
        berm = 0.97 * exp(-(((radius - 5.5) / 2.78) ** 2))
        return (
            berm
            - 0.018
            + 0.129 * sin(3.69 * u)
            + 0.034 * sin(7.38 * u + 0.32)
            + 0.11 * cos(0.386 * x + 0.11 * y)
            + 0.063 * sin(0.61 * y - 0.28 * x)
        )

    n = 425 if opt.quick else 651
    xs = sequence(-124, 124, n)
    ys = sequence(-124, 124, int(n * 0.58))
    ob = band(
        "Rippled sand",
        [[(x, y, wave(x, y)) for y in ys] for x in xs],
        sand,
        smooth=True,
    )
    box("Far floor", (0, 0, -0.64), (640, 640, 0.38), sand)
    vv = []
    ff = []
    idx = []
    # Pebbles and shell fragments. Finer material is in the surface shader.
    for i in range(3600 if opt.quick else 10500):
        x = rng.uniform(-82, 79)
        y = rng.uniform(-70, 71)
        if i % 3 == 0:
            a, b, _ = rng.choice([HOUSE, STERN, MID, REEL])
            x = a + rng.gauss(0, 7)
            y = b + rng.gauss(0, 7)
        z = wave(x, y)
        start = len(vv)
        r = 0.025 + rng.random() ** 3 * 0.091
        vv.extend(
            [
                (x + r * cos(j * pi / 3), y + 0.784 * r * sin(j * pi / 3), z - 0.013)
                for j in range(6)
            ]
        )
        vv.append((x + 0.18 * r, y + 0.1 * r, z + (0.22 + 0.48 * rng.random()) * r))
        k = rng.choice([0, 1, 1, 2, 4, 6, 7, 7, 8])
        for j in range(6):
            ff.append((start + j, start + (j + 1) % 6, start + 6))
            idx.append(k)
    ob = mesh("Shell hash and stones", vv, ff, growths[0])
    for m in growths[1:]:
        ob.data.materials.append(m)
    ob.data.polygons.foreach_set("material_index", idx)


def remains():
    wheelhouse(HOUSE, 8)
    group("01a · Encrustation and debris")
    for j in range(133):
        flower(
            (
                -5.083 + rng.uniform(-0.053, 0.11),
                rng.uniform(-2.69, 2.69),
                rng.uniform(7.32, 8.36),
            ),
            rng.uniform(0.018, 0.071),
        )
    for j in range(42):
        flower(
            (
                -5.13 + rng.uniform(-0.043, 0.043),
                rng.uniform(-0.35, 0.33),
                rng.uniform(5.38, 7.21),
            ),
            rng.uniform(0.02, 0.08),
        )
    for i in range(10):
        seaweed(
            (rng.uniform(-4.84, -3.32), rng.uniform(-1.18, 1.13), 8.53),
            rng.uniform(0.19, 0.69),
        )
    for j in range(3):
        flower((-4.97, 0, 9.32), 0.083)
    for j in range(7):
        z = 0.54 + rng.uniform(0.032, 0.15)
        u, v = rng.choice([-1, 1]) * rng.uniform(5.54, 8.42), rng.uniform(-6.82, 5.3)
        t = rng.uniform(0, 2 * pi)
        z += 0.97 * exp(-(((hypot(u, v) - 5.5) / 2.78) ** 2))
        if j % 3:
            path(
                "Frame debris",
                [
                    (
                        u + x * cos(t) - y * sin(t),
                        v + y * cos(t) + x * sin(t),
                        z + 0.13 * x,
                    )
                    for x, y in rect(1.84, 1.23, 0.19)
                ],
                0.07,
                patina,
                True,
            )
        else:
            ring("Loose round frame", (u, v, z), (0.09, 0.2, 1), 0.58, 0.087, patina)
    growth()
    hull_remains()
    broken_stern()
    debris()
    winch("05  ·  Detached two-bay reel", REEL, 7.1, 2.47, -29)
    growth()
    bottom()


def setup():
    global parent
    parent = None
    group("90  ·  Lighting and cameras")
    r = scene.render
    r.engine = "CYCLES"
    scene.cycles.samples = opt.samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 3
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.03
    r.resolution_x = opt.width
    r.resolution_y = round(opt.width * 0.625)
    r.resolution_percentage = 100
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.color_depth = "8"
    r.image_settings.compression = 30
    r.film_transparent = False
    r.use_persistent_data = True
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = 0.2
    w = bpy.data.worlds.new("North Atlantic")
    scene.world = w
    if not w.node_tree:
        w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = color("B8DCEE" if not site else "7AA6B4")
    bg.inputs[1].default_value = 0.62 if not site else 0.76

    def area(name, p, aim, energy, size, tone):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.shape = "DISK"
        data.size = size
        data.color = color(tone)[:3]
        ob = link(name, data)
        ob.location = p
        ob.rotation_euler = (
            (Vector(aim) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
        )

    if site:
        area("Front fill", (-81, -62, 23), HOUSE, 27900, 23, "FFE0B2")
        area("Dappled light", (-38, -42, 55), (0, 0, 0), 56800, 33, "B1DAD7")
        area("Top light", (48, 35, 40), (15, 2, 1), 52000, 27, "BCE0E7")
    else:
        area("Harbor light", (-24, -38, 48), (0, 0, 6), 54500, 26, "FFF0DA")
        area("Sky fill", (14, -10, 50), (2, 0, 5), 14500, 33, "D4E9FF")
        area("Edge light", (28, 41, 28), (0, 0, 5), 49800, 26, "FFF6DD")
        box("Matte backdrop", (0, 0, -6.82), (540, 540, 0.22), paper, 0.01)


def camera(name, pos, aim, width):
    cam = bpy.data.cameras.new(name)
    ob = link(name, cam)
    ob.location = pos
    ob.rotation_euler = (Vector(aim) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    cam.type = "ORTHO"
    cam.ortho_scale = width
    cam.clip_end = 1000
    return ob


def water():
    global parent
    parent = None
    group("82  ·  Water for close views")
    material = bpy.data.materials.new("Water • artistic visibility")
    if not material.node_tree:
        material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()
    target = nodes.new("ShaderNodeOutputMaterial")
    target.location = (500, 200)
    absorb = nodes.new("ShaderNodeVolumeAbsorption")
    absorb.location = (-150, 300)
    absorb.inputs["Color"].default_value = color("439D89")
    absorb.inputs["Density"].default_value = 0.057
    # Light at depth is highly variable. Emission approximates suspended haze.
    haze = nodes.new("ShaderNodeVolumePrincipled")
    haze.location = (-510, 50)
    haze.inputs["Density"].default_value = 0
    haze.inputs["Emission Color"].default_value = color("238B7D")
    haze.inputs["Emission Strength"].default_value = 0.027
    addnode = nodes.new("ShaderNodeAddShader")
    addnode.location = (250, 165)
    links.new(absorb.outputs[0], addnode.inputs[0])
    links.new(haze.outputs[0], addnode.inputs[1])
    links.new(addnode.outputs[0], target.inputs["Volume"])
    # This volume only appears in the two perspective comparisons.
    v = box("Local water", add(HOUSE, (0, 0, 15)), (110, 110, 42), material, 0)
    v.visible_shadow = False
    v.visible_diffuse = False
    v.visible_glossy = False
    v.display_type = "WIRE"
    v.hide_render = True
    v.hide_viewport = True
    scene.cycles.volume_bounces = 0
    return v


def harbor():
    global parent
    parent = None
    group("81  ·  Optional water surface")
    ocean = shader(
        "Harbor surface • imagined",
        "29616E",
        0.132,
        0.43,
        [
            (0.19, "184259"),
            (0.43, "225267"),
            (0.52, "295E72"),
            (0.65, "426E78"),
            (0.86, "8EACAA"),
        ],
        0.30,
        0.025,
    )
    p = ocean.node_tree.nodes.get("Principled BSDF")
    p.inputs["IOR"].default_value = 1.334
    p.inputs["Coat Weight"].default_value = 0.375
    p.inputs["Coat Roughness"].default_value = 0.12
    p.inputs["Transmission Weight"].default_value = 0.05

    def span(t):
        return t * 170

    def w(x, y):
        u = 0.18 * sin(0.63 * x + 0.27 * y + sin(0.2 * y) + 0.44 * sin(0.18 * x))
        v = 0.075 * cos(1.37 * y + 0.37 * x + 0.28 * sin(0.85 * x))
        r = 0.037 * sin(3.87 * y - 1.27 * x + 0.66 * sin(1.32 * x - 0.61 * y))
        return u + v + r + 0.045 * cos(3.04 * x + 1.29 * y + 0.38 * sin(1.5 * y))

    a = 310 if opt.quick else 620
    xs = [span(t) for t in sequence(-1, 1, a)]
    ob = band(
        "Harbor waterline • no draft measurement",
        [[(x, y, w(x, y)) for x in xs] for y in xs],
        ocean,
        smooth=True,
    )
    ob.hide_viewport = True
    ob.hide_render = True
    return ob


LENSES = {
    "pilotwide": {
        "position": [-12.646844764389243, 2.1626649598880126, 1.6278800715499173],
        "axes": [
            [-0.3203019807887024, -0.35492118223631236, -0.878315202818904],
            [-0.9450115296437939, 0.05508800981913833, 0.3223639558239474],
            [-0.0660291597942235, 0.9332718069105834, -0.3530494079908986],
        ],
        "resolution": [1000, 564],
        "pixels": 500.0,
    },
    "pilotfront": {
        "position": [-9.967777150855802, -3.7011743722340604, 5.110976750976266],
        "axes": [
            [0.40935119444009577, -0.23992097651130834, -0.8802667349390908],
            [-0.8681498078642801, 0.19431946155694158, -0.4566791630515173],
            [0.2806198687115381, 0.9511455576777305, -0.12874244596961243],
        ],
        "resolution": [600, 338],
        "pixels": 300.0,
    },
}


def fitted(views):

    house = bpy.data.objects["01  ·  Upright wheelhouse"]
    bpy.context.view_layer.update()
    for k, n in [("pilotwide", "A"), ("pilotfront", "B")]:
        par = LENSES[k]
        ob = camera("Illustration • " + n, (0, -2, 1), (0, 0, 0), 1)
        mat = Matrix(par["axes"]).to_4x4()
        mat.translation = Vector(par["position"])
        ob.matrix_world = house.matrix_world @ mat
        ob.data.type = "PERSP"
        ob.data.sensor_fit = "HORIZONTAL"
        ob.data.sensor_width = 36
        ob.data.lens = par["pixels"] * 36 / par["resolution"][0]
        views[n] = ob


def add(p, d):
    return Vector(p) + Vector(d)


def site_views():
    views = {
        "hero": camera("Oblique site", (-64, -163, 179), (-5, 0, 2), 144),
        "plan": camera("Site plan • north up", (-2, 0, 157), (-2, 0, 0), 157),
    }
    for tag, key, p, cam, offset, w in [
        ("house", "01 • House", HOUSE, (-30, -13, 10), (0, 0, 4.5), 20),
        ("door", "01 • Entry", HOUSE, (30, -10, 10), (0, 0, 4.6), 21),
        ("helm", "01 • Helm", HOUSE, (18, 0, 6), (-2, 0, 4.1), 9),
        ("plate", "02 • Hull", MID, (-17, -31, 24), (0, 0, 1), 37),
        ("stern", "03 • Stern", STERN, (-22, -28, 19), (0, 0, 4), 33),
        ("gear", "05 • Reel", REEL, (5, -13, 5), (0, 0, 0.05), 12.9),
    ]:
        views[tag] = camera(key, add(p, cam), add(p, offset), w)
    fitted(views)
    return views


def cameras():
    if site:
        v = site_views()
        ob = v["helm"]
        ob.location = add(HOUSE, (3.51, 0.32, 5.42))
        ob.rotation_euler = (
            (add(HOUSE, (-2.1, 0.11, 3.78)) - ob.location)
            .to_track_quat("-Z", "Y")
            .to_euler()
        )
        ob.data.type = "PERSP"
        ob.data.lens = 18
        ob.data.clip_start = 0.035
        return v
    return {
        "hero": camera(
            "01   ·  Reconstructed, port bow", (-55, -82, 31), (0, 0, 11.48), 78 + ex
        ),
        "beam": camera("02   ·  Same-scale profile", (0, -125, 13.8), (0, 0, 13.8), 78),
        "stern": camera("03   ·  Stern gear", (70, -50, 47), (1, 0, 10.8), 78 + ex),
        "deck": camera(
            "04   ·  Working deck", (X(55), -39, 43), (X(11), 0, 7.5), 53 + ex * 0.7
        ),
        "afloat": camera(
            "05   ·  Painted appearance afloat", (-61, -111, 39), (0, 0, 13.24), 74 + ex
        ),
        "roof": camera(
            "06   ·  Forward house", (X(-38), -19, 21), (X(-11), 0, 11.15), 24.7
        ),
        "above": camera(
            "07   ·  Arrangement, looking down", (0, 0, 100), (0, 0, 0), 79
        ),
        "spin": camera("08   ·  Rotate, port bow", (-55, -82, 34), (0, 0, 12.8), 84),
    }


def configure(v, name, environment):
    scene.camera = v[name]
    scene.render.resolution_x = opt.width
    scene.render.resolution_y = round(opt.width * 0.625)
    if site:
        environment.hide_render = name not in ("A", "B")
        bpy.data.objects["Illumination for detail"].hide_render = name not in (
            "helm",
            "door",
        )
        if name in ("A", "B"):
            scene.render.resolution_x, scene.render.resolution_y = (
                (1000, 564) if name == "A" else (600, 338)
            )
    else:
        environment.hide_render = name != "afloat"
        bpy.data.objects["Edge light"].data.energy = (
            14200 if name == "afloat" else 49800
        )
        bpy.data.objects["Matte backdrop"].hide_render = name in ("afloat", "beam")
        if name == "afloat":
            scene.render.resolution_y = round(opt.width * 0.644)


def label_scene(views):
    msg = """PROJECT SALVAGE    /    STELLWAGEN BANK

AI reconstruction. No human has verified this interpretation.
The boat remains unidentified. Do not infer new measurements, equipment
brands, crew actions, cause, loss date, precise location or vessel identity.

The scene uses one model unit per foot. This is a comparison aid.
The 55 and 65 ft cases are separate alternatives with identical cabins.
Overall form and underwater lines are conjectural. The schematic site
uses centers from NOAA's drawing. It does not reproduce survey positions.

Reported: light blue and white steel hull, upright pilothouse, separate
partly buried hull section, inverted stern, missing propeller, bent shaft,
detached reel, partial helm, controls and radio gear.
Observed patterns: grouped openings, aft entrance, small triangular form,
two apparent reel bays. Material, scale and exact function remain open.
Illustrative: rig, paint layout, supports, electronics, hull lines, weathering,
growth and burial, framing, true dimensions and break edges.

Select a named collection to inspect a component. Camera views in the
presentation collection show different comparisons. A and B use trial
pinhole cameras. Fit and limitations are in the study on the project site.
Colored studio outlines in solid view are only a preview. Render for materials.
"""
    txt = bpy.data.texts.new("READ FIRST • evidence and assumptions")
    txt.write(msg + "\n" + scene["case"] + "\n" + scene["drawing"] + "\n")
    for key, ob in views.items():
        ob["view"] = key
    for name, c in groups.items():
        if name.startswith("90"):
            c.hide_select = True
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.overlay.show_overlays = False
                space.shading.type = "SOLID"
                space.shading.color_type = "MATERIAL"
                space.shading.show_cavity = True
                space.shading.cavity_type = "WORLD"
                space.shading.show_shadows = True
                space.shading.show_specular_highlight = True
                space.clip_end = 1800
                space.lens = 50
                region = space.region_3d
                region.view_distance = 122 if site else 68 + ex
                region.view_rotation = scene.camera.rotation_euler.to_quaternion()
                region.view_location = (-4, 0, 1) if site else (0, 0, 11.5)
                region.view_perspective = "ORTHO"
            if area.type == "TEXT_EDITOR":
                area.spaces.active.text = txt
    scene.render.use_stamp_note = True
    scene.render.stamp_note_text = (
        "AI reconstruction. No human verification. Project Salvage."
    )
    scene.render.use_stamp = False
    scene.render.use_file_extension = True
    scene.render.filepath = "//renders/" + opt.mode + "-"
    scene.render.resolution_x = 2200
    scene.render.resolution_y = 1375
    scene.cycles.samples = 32
    scene.cycles.device = "CPU"
    bpy.context.view_layer.update()


def render(slug):
    output_file = out / (opt.mode + "-" + slug + ".png")
    if output_file.exists():
        raise FileExistsError("Choose a new output directory for " + output_file.name)
    scene.render.filepath = str(output_file)
    bpy.ops.render.render(write_still=True)


def main():
    if site:
        remains()
    else:
        intact()
    setup()
    env = water() if site else harbor()
    views = cameras()
    if opt.save:
        configure(views, "hero", env)
        label_scene(views)
        path = out / ("Stellwagen-" + ("Wreck" if site else opt.mode + "ft") + ".blend")
        if path.exists():
            raise FileExistsError("Use a new directory to protect existing models")
        bpy.ops.wm.save_as_mainfile(
            filepath=str(path), compress=True, check_existing=True
        )
        print(
            "Model",
            path.name,
            "objects",
            len(bpy.data.objects),
            "geometries",
            len(bpy.data.meshes),
        )
        scene.cycles.samples = opt.samples
    if opt.dry:
        return
    for name in opt.views.split(",") if opt.views else ():
        configure(views, name, env)
        render(name)
    if opt.turn:
        if site:
            raise ValueError("Orbit frames are for the intact boats only")
        configure(views, "spin", env)
        ob = views["spin"]
        for i in range(opt.start, opt.end or opt.turn):
            a = radians(-122) + i * 2 * pi / opt.turn
            target = Vector((0, 0, 12.25))
            ob.location = (cos(a) * 130, sin(a) * 130, 46)
            ob.rotation_euler = (
                (target - ob.location).to_track_quat("-Z", "Y").to_euler()
            )
            # Same framing in both cases to show the extra ten feet.
            ob.data.ortho_scale = 84
            render("spin-%02d" % i)


main()
