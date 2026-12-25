from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (0, 0, 0)
SEED = 11
VIEW_WIDTH = 1.0

DAYLIGHT = 0.3788  # loş gün ışığı
LANTERN_LIGHT = 1.10  # çanların içindeki ışık
RINGING = {  # çalan çanlar: sıra -> (eğilme açısı, ışık)
    0: (-0.328, 1.936), 1: (0.289, 1.610), 2: (0.384, 1.824), 3: (-0.033, 1.213),
    4: (0.339, 1.920), 5: (0.198, 1.819), 9: (-0.160, 1.688), 11: (0.062, 1.304),
}
STRUCK_BELL, STRUCK_GLOW = 1, 0.192  # son vurulan çan ve parıltısı

FRAME_WIDTH = 736.0
CAMERA_CENTER = (374.0, 694.0)
DENSITY = 1.35

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.71
BRIGHTNESS = 1.22
VIVID = 1.10
SHARPNESS = 0.80
GLOW_TINT = 0.25
EDGE_CONTRAST, EDGE_SHARE = 0.07, 0.26
EDGE_FILL = 0.35
EDGE_LIGHT = 1.12
DARKEST_LETTER = 0.030
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"
HUD_SIZE, HUD_MARGIN = 26, 56
USERNAME = "diamondart.dev"
HUD_COLOR = (225, 225, 230)
HUD_DIM = (136, 122, 100)

KNOT = (376.0, 884.0, 30.0)
BELLS = (
    (340, 438), (413, 428), (384, 466), (298, 467), (418, 496), (474, 503), (538, 494), (208, 510),
    (294, 512), (356, 514), (257, 530), (434, 540), (527, 546), (155, 546), (328, 552), (222, 566),
    (306, 588), (392, 572), (466, 584), (497, 566), (179, 597), (230, 620), (264, 596), (358, 606),
    (327, 628), (402, 634), (432, 612), (536, 616), (494, 634), (225, 670), (286, 660), (362, 654),
    (455, 656), (430, 688), (514, 690), (281, 702), (452, 728), (403, 728), (326, 704),
)
BELL_SIZE = (28.0, 31.5)
BELL_TALL, BELL_TURN, BELL_WAIST = 0.90, 2.20, 0.94
RIM_FLARE, RIM_DROP, RIM_CURL, RIM_NOTCH = 0.16, 0.44, 0.22, 0.80
RIM_FACING, RIM_CREASE = 0.80, 0.42
BELL_RIDGE = 0.035
BELL_LEAN, BELL_TILT = 0.26, (-0.08, 0.34)

RACEMES = (
    (13, ((318, 770), (250, 610), (190, 506))),
    (7, ((326, 740), (278, 560), (246, 462))),
    (3, ((346, 720), (326, 540), (330, 424))),
    (0, ((358, 700), (330, 510), (304, 392))),
    (1, ((376, 700), (374, 480), (378, 378))),
    (5, ((396, 720), (430, 560), (440, 456))),
    (6, ((412, 740), (470, 560), (500, 446))),
    (27, ((420, 770), (488, 650), (500, 568))),
    (34, ((424, 800), (464, 712), (482, 642))),
    (20, ((310, 800), (244, 650), (212, 556))),
    (29, ((332, 820), (276, 714), (258, 630))),
)
RACEME_FEET = (292, 306, 330, 344, 360, 378, 392, 406, 420, 318, 368)
FOOT_HEIGHT = (1092, 1150)
STEM_RADIUS, PEDICEL_RADIUS = 3.5, 1.9
PEDICEL_ARCH = 26.0

LEAVES = (
    (((370, 874), (322, 740), (276, 630), (228, 530), (178, 430)), 46, -70, 10, 0.1),
    (((384, 874), (436, 770), (506, 630), (570, 520), (617, 444)), 40, -74, -10, -0.1),
    (((386, 876), (452, 786), (532, 680), (596, 590), (622, 498)), 36, -58, -8, 0.2),
    (((384, 878), (450, 806), (526, 734), (600, 650), (664, 606)), 46, -40, -10, 0.1),
    (((380, 866), (376, 800), (366, 720), (352, 600)), 36, -28, 6, 0.0),
    (((410, 868), (420, 800), (440, 730), (452, 640)), 34, -32, -6, 0.1),
    (((368, 878), (312, 826), (230, 778), (160, 790), (160, 884)), 24, -20, 12, 0.9),
    (((372, 872), (286, 800), (170, 694), (34, 637)), 48, 4, 12, 0.0),
    (((374, 876), (330, 846), (286, 806), (236, 778)), 40, 16, 8, 0.1),
    (((378, 876), (470, 806), (600, 734), (728, 746)), 42, 22, -14, 0.5),
)
LEAF_FOLD, LEAF_VEIN = 0.42, 0.10

RIBBONS = (
    (((376, 886, 34), (408, 872, 44), (440, 894, 54), (450, 932, 52), (424, 936, 46), (398, 908, 44), (380, 888, 46)), 10.0, (0.5, 1.5, 2.4), True),
    (((374, 886, 34), (346, 864, 44), (310, 876, 54), (297, 914, 56), (318, 940, 50), (352, 922, 46), (372, 890, 46)), 10.5, (0.4, 1.4, 2.6), True),
    (((382, 884, 36), (430, 884, 46), (470, 930, 42), (489, 990, 36), (468, 1068, 34)), 12.0, (0.6, 0.1, -0.5), False),
    (((372, 890, 36), (356, 968, 46), (306, 1076, 44), (212, 1146, 40)), 7.5, (0.3, -0.4, 0.6), False),
    (((380, 890, 40), (405, 960, 54), (400, 1042, 52), (350, 1122, 50), (322, 1212, 48)), 15.0, (0.2, 0.5, -0.2), False),
)
RIBBON_FOLD = 0.12
KNOT_SIZE = (14.0, 11.0, 12.0)

BEAM_TOP, BEAM_AIM = (64.0, -120.0), (306.35, 520.0)
BEAM_WIDTH, BEAM_SPREAD, BEAM_REACH = 92.0, 0.085, 600.0
BEAM_LIGHT, BEAM_FRONT = 0.60, 0.16
BEAM_SHAFTS = 0.12
BEAM_COLOR = (238, 176, 104)
LIGHT = (-0.559, -0.70, 0.56)
KEY_LIGHT, DIFFUSE_WRAP = 1.80, 0.16
KEY_COLOR = (255, 233, 172)
POOL_FLOOR, POOL_WIDTH, POOL_REACH, POOL_SHIFT = 0.20, 215.0, 790.0, -70.0
FILL_DIRECTION, FILL_LIGHT, FILL_COLOR = (0.70, 0.05, 0.70), 0.17, (170, 194, 220)
AMBIENT, AMBIENT_COLOR = 0.18, (206, 220, 206)
THIN_LIGHT = 0.42
LIMB_DARK = 0.46
SHADOW_STEPS = (3, 6, 10, 15, 21, 28, 37, 48, 62, 78)
SHADOW_BIAS, SHADOW_SOFT, SHADOW_THICK = 1.2, 5.0, 70.0
SHADOW_LIGHT = 0.30
NOOK_RADIUS, NOOK_DEPTH, NOOK_DARK = 7.0, 34.0, 0.74

BELL_COLOR, BELL_CROWN, BELL_INSIDE = (250, 247, 230), (214, 222, 150), (196, 190, 140)
STEM_COLOR, PEDICEL_COLOR, FOOT_COLOR = (112, 148, 52), (168, 190, 78), (70, 104, 56)
LEAF_COLOR, LEAF_RIB = (86, 122, 54), (146, 168, 90)
SATIN_COLOR, SATIN_SHINE = (190, 184, 174), (255, 240, 214)
SATIN_LIGHT, SATIN_SHEEN = 0.60, 0.20
GLOW_COLOR = (255, 196, 100)
EMBER_LIGHT, EMBER_CENTER, EMBER_REACH = 0.62, (350.0, 620.0), (230.0, 190.0)

SWAY_LEAN = (  # rüzgârın her dayanak noktasını kaydırdığı miktar (x, y)
    (-4.06, -1.23), (-4.43, -1.27), (-5.21, -1.02), (-5.22, -0.83), (-4.15, -1.24), (-5.13, -1.13), (-3.26, -1.01),
    (-5.17, -0.69), (-4.35, -1.27), (-4.66, -1.28), (-5.22, -0.99), (-5.18, -0.71), (-3.30, -1.02), (-4.87, -1.25),
    (-3.53, -1.10), (-4.06, -1.23), (-3.72, -1.15), (-5.18, -0.72), (-5.02, -1.20), (-5.23, -0.90),
    (-1.54, -0.03), (-5.79, -1.72), (-4.60, -1.43), (-2.95, -0.77), (-2.53, -0.56), (-0.39, 0.64), (-3.61, -1.06),
    (-1.93, -0.25), (-5.31, -1.63), (-1.18, 0.18),
    (0.0, 0.0), (-0.86, -0.25), (-1.02, -0.23), (-0.71, -0.19), (-0.59, -0.18),
    (1.66, 2.61), (3.11, 3.19), (2.12, 2.85),
)
SWAY_REACH = 84.0
DUST = 260
DUST_LIGHT, DUST_SIZE, DUST_SPREAD = 2.0, (0.9, 2.8), 1.35
DUST_COLOR = (255, 196, 96)
SHED_GRAINS = (  # çandan dökülen polen taneleri: (x, y, boyut, ışık)
    (413.5, 450.6, 1.83, 0.987), (417.3, 456.4, 1.76, 1.142), (415.2, 454.5, 1.05, 1.139),
    (384.2, 488.1, 1.45, 0.177), (417.9, 516.0, 1.79, 0.020),
)
SPARKLES = (  # yıldız parıltıları: (x, y, boy, ışık)
    (207.2, 626.4, 16.24, 0.631), (297.5, 903.9, 13.61, 0.153), (289.5, 672.7, 23.83, 0.042),
    (319.2, 475.0, 22.27, 0.312), (526.1, 594.8, 13.41, 0.075), (387.2, 489.0, 27.95, 0.649),
    (335.8, 536.0, 28.94, 0.060), (321.1, 1053.4, 17.68, 0.666), (305.7, 681.2, 12.09, 0.633),
    (382.8, 716.5, 23.07, 0.066), (484.9, 522.3, 21.69, 0.046), (398.7, 908.7, 23.98, 0.034),
    (406.7, 693.0, 14.91, 0.165), (203.1, 553.4, 12.00, 0.439), (214.4, 688.4, 13.59, 0.705),
    (461.2, 697.4, 27.51, 0.103), (338.7, 1152.3, 16.09, 0.349), (374.4, 648.4, 20.71, 0.056),
)
SPARKLE_WIDTH = 1.1
SPARKLE_LIGHT = 3.0
SPARKLE_COLOR = (255, 240, 206)

LIGHT_RANGE = 3.0
BLOOM_SCALE = 4
BLOOM_RADII = (2, 6, 18)
BLOOM_GAINS = (0.20, 0.18, 0.17)
BLOOM_THRESHOLD = 0.42
BLOOM_CEILING = 1.0
BLOOM_TINT = (1.0, 0.84, 0.58)

NONE_M, BEAM_M, BELL_M, STEM_M, LEAF_M, SATIN_M, MOTE_M, SPARK_M = range(8)
WORDS = {
    BEAM_M: "lightfalls",
    BELL_M: "lilyofthevalleybell",
    STEM_M: "stem",
    LEAF_M: "leaf",
    SATIN_M: "satinribbon",
    MOTE_M: "\u00b7*",
    SPARK_M: "*+\u00b7",
}
EDGE_CHARS = "/\\|_-=()[]<>^v~'`\",.:;+*LJTYV7rjilcoxzbdpq"
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
NORMAL, ALBEDO = slice(0, 3), slice(3, 6)
GLOSS, GLOW, DEPTH, NOOK, THIN = 6, 7, 8, 9, 10
CHANNELS = 11
FAR = -110.0
TAU = 2 * math.pi


def tone(color) -> np.ndarray:
    return np.array(color, np.float32) / 255.0


def smoothstep(low, high, value):
    t = np.clip((value - low) / (high - low), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mix(first, second, amount) -> np.ndarray:
    return first + (second - first) * np.asarray(amount, np.float32)[..., None]


def unit(vector) -> np.ndarray:
    vector = np.asarray(vector, np.float32)
    return vector / np.maximum(np.linalg.norm(vector, axis=-1, keepdims=True), 1e-6)


def spline(points, t: np.ndarray) -> np.ndarray:
    points = np.asarray(points, np.float32)
    padded = np.concatenate([2 * points[:1] - points[1:2], points, 2 * points[-1:] - points[-2:-1]])
    place = np.clip(t, 0.0, 1.0) * (len(points) - 1)
    index = np.minimum(place.astype(np.int64), len(points) - 2)
    f = (place - index).astype(np.float32).reshape(-1, *[1] * (points.ndim - 1))
    a, b, c, d = (padded[index + k] for k in range(4))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def box_blur(image: np.ndarray, radius: int, axis: int) -> np.ndarray:
    pad = [(0, 0)] * image.ndim
    pad[axis] = (radius + 1, radius)
    total = np.cumsum(np.pad(image, pad), axis=axis, dtype=np.float32)
    size, width = image.shape[axis], 2 * radius + 1
    high = np.take(total, np.arange(width, width + size), axis=axis)
    return ((high - np.take(total, np.arange(size), axis=axis)) / width).astype(np.float32)


def soft_blur(image: np.ndarray, radius: int) -> np.ndarray:
    for _ in range(3):
        image = box_blur(box_blur(image, radius, 0), radius, 1)
    return image


def surface_normals(place: np.ndarray) -> np.ndarray:
    down, across = np.gradient(place, axis=-3), np.gradient(place, axis=-2)
    normal = np.cross(down, across)
    normal[..., -1, :, :] = normal[..., -2, :, :]
    normal = unit(normal)
    return normal * np.where(normal[..., 2:] < 0, -1, 1)


def turning(angles: np.ndarray) -> np.ndarray:
    (cx, cy, cz), (sx, sy, sz) = np.cos(angles).T, np.sin(angles).T
    zero, one = np.zeros_like(cx), np.ones_like(cx)
    tilt = np.stack([one, zero, zero, zero, cx, -sx, zero, sx, cx], -1).reshape(-1, 3, 3)
    roll = np.stack([cy, zero, sy, zero, one, zero, -sy, zero, cy], -1).reshape(-1, 3, 3)
    spin = np.stack([cz, -sz, zero, sz, cz, zero, zero, zero, one], -1).reshape(-1, 3, 3)
    return (tilt @ roll @ spin).astype(np.float32)


class Cloud:
    def __init__(self):
        self.places, self.traits, self.kinds = [], [], []

    def add(self, place, normal, color, kind: int, gloss=0.0, glow=0.0, nook=1.0, thin=0.0) -> None:
        shape = place.shape[:-1]
        traits = np.empty((*shape, CHANNELS), np.float32)
        traits[..., NORMAL], traits[..., ALBEDO] = normal, color
        for channel, value in ((GLOSS, gloss), (GLOW, glow), (DEPTH, place[..., 2]), (NOOK, nook), (THIN, thin)):
            traits[..., channel] = value
        self.places.append(place.reshape(-1, 3))
        self.traits.append(traits.reshape(-1, CHANNELS))
        self.kinds.append(np.full(math.prod(shape), kind, np.uint8))

    def flatten(self, scene: Scene) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        place, traits, kinds = (np.concatenate(part) for part in (self.places, self.traits, self.kinds))
        spot = np.floor(place[:, :2] * scene.k + scene.shift).astype(np.int64)
        inside = np.flatnonzero((spot >= 0).all(axis=1) & (spot[:, 0] < scene.width) & (spot[:, 1] < scene.height))
        depth = ((place[inside, 2] + 400) * 60).clip(0, 65535).astype(np.uint16)
        order = inside[np.argsort(depth, kind="stable")]
        pixel = spot[order, 1] * scene.width + spot[order, 0]
        scene.owner[pixel] = order
        pixel = pixel[scene.owner[pixel] == order]
        owner = scene.owner[pixel]
        return pixel, traits[owner], kinds[owner]


def add_tube(cloud: Cloud, line: np.ndarray, radius: np.ndarray, color: np.ndarray, density: float) -> None:
    v = np.linspace(-1, 1, math.ceil(2 * float(radius.max()) * density) + 2, dtype=np.float32)
    along = unit(np.gradient(line, axis=0))
    side = unit(np.cross(along, np.array([0, 0, 1], np.float32)))
    front = np.cross(side, along)
    front = front * np.where(front[:, 2:] < 0, -1, 1)
    normal = side[:, None] * v[None, :, None] + front[:, None] * np.sqrt(1 - v ** 2)[None, :, None]
    cloud.add(line[:, None] + normal * radius[:, None, None], normal, color[:, None], STEM_M, gloss=0.20, thin=0.5)


class Bell:
    def __init__(self, center, density: float, rng: np.random.Generator):
        self.size = rng.uniform(*BELL_SIZE)
        outward = (center[0] - KNOT[0]) / 200
        lean = BELL_LEAN * np.clip(outward, -1, 1) + rng.normal(0, 0.06)
        depth = 14 + 0.17 * (center[1] - 560) - 22 * outward ** 2 + rng.uniform(-9, 9)
        self.center = np.array([*center, depth], np.float32)
        tilt = turning(np.array([[rng.uniform(*BELL_TILT), 0, 0]]))[0]
        self.rest = turning(np.array([[0, rng.uniform(0, TAU), 0]]))[0] @ tilt.T @ self._roll(lean)
        self.crown = np.array([0, -BELL_TALL * self.size, 0], np.float32) @ self.rest
        self.top = self.center + self.crown
        self._shape(density)

    @staticmethod
    def _roll(angle: float) -> np.ndarray:
        c, s = math.cos(angle), math.sin(angle)
        return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], np.float32)

    def _shape(self, density: float) -> None:
        rows, cols = math.ceil(2.9 * self.size * density), math.ceil(TAU * 1.05 * self.size * density)
        t = np.linspace(0, 1, rows, dtype=np.float32)[:, None]
        angle = np.linspace(0, TAU, cols, endpoint=False, dtype=np.float32)[None]
        point = (1 - np.abs(2 * ((6 * angle / TAU) % 1.0) - 1)) ** 1.2
        bend = BELL_TURN * np.minimum(t / 0.80, 1)
        rim = np.clip((t - 0.80) / 0.20, 0, 1)
        radius = BELL_WAIST * np.sin(bend) ** 0.88 * (1 + BELL_RIDGE * (np.abs(np.sin(3 * angle)) - 0.5) * np.sin(bend))
        tall = -BELL_TALL * np.cos(bend)
        opened = radius + (RIM_FLARE * rim + RIM_CURL * rim ** 4) * (1 - RIM_NOTCH + RIM_NOTCH * point)
        drop = tall + RIM_DROP * rim * (1 - RIM_NOTCH + RIM_NOTCH * point)
        place = self._ring(opened, drop, angle)
        down, around = np.gradient(place, axis=0), np.roll(place, -1, 1) - np.roll(place, 1, 1)
        normal = unit(np.cross(around, down))
        normal = normal * (1 if float((normal * place)[rows // 2].sum()) > 0 else -1)
        normal[:2] = (0, -1, 0)
        outward = np.stack(np.broadcast_arrays(np.cos(angle), np.float32(-0.45), np.sin(angle)), -1)
        normal = unit(normal + (outward - normal) * (RIM_FACING * rim)[..., None])
        seam = 1 - 0.10 * np.exp(-(np.sin(3 * angle) / 0.16) ** 2) * smoothstep(0.15, 0.5, t)
        seam = seam * (1 - RIM_CREASE * np.exp(-((t - 0.80) / 0.035) ** 2)) * (1 - 0.30 * rim * (1 - point))
        color = mix(tone(BELL_CROWN), tone(BELL_COLOR), np.broadcast_to(smoothstep(0.04, 0.26, t), seam.shape)) * seam[..., None]
        glow = (0.16 + 0.95 * smoothstep(0.10, 0.85, t) ** 1.3) * seam ** 1.6
        inside = np.broadcast_to(tone(BELL_INSIDE), color.shape)
        shells = ((place, normal, color, 0.20, glow, 1.0, 0.0), (0.95 * place, -normal, inside, 0.0, 1.5 * glow, 0.55, 0.42))
        parts = []
        for spot, way, paint, gloss, warm, nook, start in shells:
            way = way @ self.rest
            seen = (way[..., 2] > -0.45) & (t >= start)
            count = int(seen.sum())
            parts.append((spot[seen] @ self.rest * self.size, way[seen], paint[seen],
                          np.full(count, gloss, np.float32), warm[seen], np.full(count, nook, np.float32)))
        self.place, self.normal, self.color, self.gloss, self.glow, self.nook = (np.concatenate(part) for part in zip(*parts))
        self.place = self.place - self.crown

    @staticmethod
    def _ring(radius: np.ndarray, tall: np.ndarray, angle: np.ndarray) -> np.ndarray:
        radius, tall, angle = np.broadcast_arrays(radius, tall, angle)
        return np.stack([radius * np.cos(angle), tall, radius * np.sin(angle)], -1).astype(np.float32)

    def build(self, swing: float, light: float) -> Cloud:
        turn = self._roll(swing)
        cloud = Cloud()
        cloud.add((self.place @ turn + self.top).astype(np.float32), self.normal @ turn, self.color, BELL_M,
                  gloss=self.gloss, glow=light * self.glow, nook=self.nook, thin=1.0)
        return cloud


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.shift = np.array([width / 2, height / 2], np.float32) - np.array(CAMERA_CENTER, np.float32) * self.k
        self.density = self.k * DENSITY
        self.owner = np.zeros(width * height, np.int64)
        self.bells = [Bell(center, self.density, np.random.default_rng((SEED, i))) for i, center in enumerate(BELLS)]
        self.tops = np.array([bell.top for bell in self.bells])
        self.swing, self.glow = np.zeros(len(self.bells)), np.full(len(self.bells), LANTERN_LIGHT)
        for index, (swing, light) in RINGING.items():
            self.swing[index], self.glow[index] = swing, light
        self.ember = float(self.glow.mean())
        top = np.array(BEAM_TOP)
        self.beam_way = ((np.array(BEAM_AIM) - top) / np.linalg.norm(np.array(BEAM_AIM) - top)).astype(np.float32)
        self.light = unit(LIGHT)
        self._build_racemes(np.random.default_rng((SEED, 100)))
        self._build_sway()
        self._build_dust(np.random.default_rng((SEED, 101)))

    def _build_racemes(self, rng: np.random.Generator) -> None:
        self.racemes, self.pedicels = [], []
        for (tip, path), foot in zip(RACEMES, RACEME_FEET):
            depth = np.linspace(-6, self.tops[tip, 2] - 4, len(path) + 1)[1:]
            bend = [(*spot, z) for spot, z in zip(path, depth)]
            tie = (KNOT[0] + 0.07 * (path[1][0] - KNOT[0]), KNOT[1], rng.uniform(-6, 10))
            base = (foot, rng.uniform(*FOOT_HEIGHT), rng.uniform(-8, 12))
            middle = tuple(0.5 * (np.array(base) + tie))
            apex, top = np.array(bend[-1]), self.tops[tip]
            hook = np.array([0.22 * apex[0] + 0.78 * top[0], 0.72 * apex[1] + 0.28 * top[1], top[2]])
            self.racemes.append(spline([base, middle, tie, *bend, hook, top], np.linspace(0, 1, 120)))
        tips = {tip for tip, _ in RACEMES}
        for index, top in enumerate(self.tops):
            if index in tips:
                continue
            best = (math.inf, 0, 0)
            for number, line in enumerate(self.racemes):
                gap = line[:, :2] - top[:2]
                cost = np.hypot(gap[:, 0], gap[:, 1] - 16) + 400 * (np.arange(len(line)) < 48) + 60 * (np.abs(gap[:, 0]) < 12)
                place = int(np.argmin(cost))
                best = min(best, (float(cost[place]), number, place))
            _, number, place = best
            start = self.racemes[number][place]
            high = min(start[1], top[1]) - PEDICEL_ARCH * rng.uniform(0.8, 1.3)
            first, second = np.array([0.85 * start[0] + 0.15 * top[0], high, start[2]]), np.array([top[0], high, top[2]])
            t = np.linspace(0, 1, 40)[:, None]
            line = (1 - t) ** 3 * start + 3 * t * (1 - t) ** 2 * first + 3 * t ** 2 * (1 - t) * second + t ** 3 * top
            self.pedicels.append(line)

    def _build_sway(self) -> None:
        anchors = list(BELLS[::2]) + [line[-1] for line, *_ in LEAVES]
        anchors += [KNOT[:2], (300, 850), (460, 850), (376, 980), (376, 1130)]
        anchors += [line[-1][:2] for line, *_ in RIBBONS[2:]]
        anchors = np.array(anchors, np.float32)
        self.sway_shrink = 8
        rows, cols = (math.ceil(side / self.sway_shrink) + 1 for side in (self.height, self.width))
        x = (np.arange(cols) * self.sway_shrink - self.shift[0]) / self.k
        y = (np.arange(rows) * self.sway_shrink - self.shift[1]) / self.k
        far = (x[None, :, None] - anchors[:, 0]) ** 2 + (y[:, None, None] - anchors[:, 1]) ** 2
        weight = np.exp(-far / SWAY_REACH ** 2)
        weight = (weight / (weight.sum(axis=2, keepdims=True) + 0.02)).astype(np.float32)
        self.bend = (weight @ np.array(SWAY_LEAN, np.float32)) * self.k

    def _build_dust(self, rng: np.random.Generator) -> None:
        self.dust_along, self.dust_across = rng.random(DUST), np.clip(rng.normal(0, 0.75, DUST), -2, 2)
        self.dust_size = DUST_SIZE[0] + (DUST_SIZE[1] - DUST_SIZE[0]) * rng.random(DUST) ** 3
        self.dust_shine = 0.55 + 0.45 * np.sin(TAU * rng.random(DUST))

    def _beam_place(self, x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        dx, dy = x - BEAM_TOP[0], y - BEAM_TOP[1]
        return dx * self.beam_way[0] + dy * self.beam_way[1], dx * self.beam_way[1] - dy * self.beam_way[0]

    def _beam(self) -> np.ndarray:
        x = ((np.arange(self.width, dtype=np.float32) - self.shift[0]) / self.k)[None]
        y = ((np.arange(self.height, dtype=np.float32) - self.shift[1]) / self.k)[:, None]
        along, across = self._beam_place(x, y)
        along = np.maximum(along, 0)
        share = across / (BEAM_WIDTH + BEAM_SPREAD * along)
        shafts = 1 + BEAM_SHAFTS * (np.sin(5.2 * share + 4.570) + 0.6 * np.sin(9.4 * share - 3.270))
        return np.exp(-share ** 2) * shafts / (1 + (along / BEAM_REACH) ** 5)

    def _greens(self) -> Cloud:
        cloud = Cloud()
        for line in self.racemes:
            t = np.linspace(0, 1, math.ceil(800 * self.density))
            color = mix(tone(FOOT_COLOR), tone(STEM_COLOR), smoothstep(0.36, 0.62, t))
            color = color + (tone(PEDICEL_COLOR) - color) * smoothstep(0.70, 1.0, t)[:, None]
            path = spline(line, t).astype(np.float32)
            add_tube(cloud, path, (STEM_RADIUS * (1.06 - 0.50 * t)).astype(np.float32), color, self.density)
        for line in self.pedicels:
            t = np.linspace(0, 1, math.ceil(130 * self.density) + 2)
            path = spline(line, t).astype(np.float32)
            color = np.tile(tone(PEDICEL_COLOR), (len(t), 1))
            add_tube(cloud, path, np.full(len(t), PEDICEL_RADIUS, np.float32), color, self.density)
        for number, leaf in enumerate(LEAVES):
            self._leaf(cloud, *leaf, np.random.default_rng((SEED, 200 + number)))
        return cloud

    def _leaf(self, cloud: Cloud, path, width: float, depth: float, arch: float, twist: float, rng: np.random.Generator) -> None:
        line = np.array([(*spot, depth + 10 * k) for k, spot in enumerate(path)], np.float32)
        length = float(np.linalg.norm(np.diff(line, axis=0), axis=1).sum())
        u = np.linspace(0, 1, math.ceil(1.25 * length * self.density) + 3, dtype=np.float32)
        v = np.linspace(-1, 1, math.ceil(2.3 * width * self.density) + 4, dtype=np.float32)
        spot = spline(line, u).astype(np.float32)
        along = unit(np.gradient(spot, axis=0))
        side = unit(np.stack([-along[:, 1], along[:, 0], np.zeros(len(u))], -1))
        half = width * np.clip(np.sin(math.pi * (0.10 + 0.90 * u) ** 0.92), 0, 1) ** 0.85
        half = half + 2.2 * np.sin(7 * u + rng.uniform(0, TAU)) * np.sin(math.pi * u)
        roll = twist * smoothstep(0.35, 1.0, u) * 1.2
        fold = LEAF_FOLD * np.abs(v) - 0.20 * v ** 2
        place = spot[:, None] + side[:, None] * (half * np.cos(roll))[:, None, None] * v[None, :, None]
        place[..., 2] += half[:, None] * (fold * np.cos(roll)[:, None] + 0.7 * v * np.sin(roll)[:, None]) + arch * np.sin(math.pi * u)[:, None]
        rib = np.exp(-(v / 0.045) ** 2) * (1 - 0.6 * u[:, None])
        veins = 1 + LEAF_VEIN * np.cos(v * 17 + rng.uniform(0, TAU)) * (1 - np.abs(v)) + 0.06 * np.sin(5 * u[:, None] + 3 * v)
        color = mix(tone(LEAF_COLOR), tone(LEAF_RIB), np.clip(0.75 * rib + 0.10, 0, 1)) * veins[..., None]
        nook = (0.40 + 0.60 * smoothstep(0.02, 0.35, u))[:, None] * np.ones_like(v)
        cloud.add(place.astype(np.float32), surface_normals(place), color, LEAF_M, gloss=0.16, nook=nook, thin=0.6)

    def _bow(self) -> Cloud:
        cloud = Cloud()
        for line, width, twist, is_loop in RIBBONS:
            self._ribbon(cloud, np.array(line, np.float32), width, twist, is_loop)
        turn = np.linspace(0, math.pi, math.ceil(60 * self.density), dtype=np.float32)
        tall = np.linspace(-1, 1, math.ceil(44 * self.density), dtype=np.float32)[:, None]
        ring = np.sqrt(np.clip(1 - np.abs(tall) ** 2.6, 0, 1)) * (1 + 0.06 * np.sin(8 * tall + 1.6 * np.cos(turn)))
        wide, high, deep = KNOT_SIZE
        place = np.stack([wide * ring * np.cos(turn), high * tall * np.ones_like(ring), deep * ring * np.sin(turn)], -1)
        place = (place + (KNOT[0], KNOT[1], 54.0)).astype(np.float32)
        cloud.add(place, surface_normals(place), tone(SATIN_COLOR), SATIN_M, gloss=1.0)
        return cloud

    def _ribbon(self, cloud: Cloud, line: np.ndarray, width: float, twist, is_loop: bool) -> None:
        length = float(np.linalg.norm(np.diff(line, axis=0), axis=1).sum())
        u = np.linspace(0, 1, math.ceil(1.35 * length * self.density) + 4, dtype=np.float32)
        v = np.linspace(-1, 1, math.ceil(2.4 * width * self.density) + 4, dtype=np.float32)
        spot = spline(line, u).astype(np.float32)
        along = unit(np.gradient(spot, axis=0))
        side = unit(np.stack([-along[:, 1], along[:, 0], np.zeros(len(u))], -1))
        roll = spline(np.array(twist, np.float32)[:, None], u)[:, 0]
        half = width * (0.35 + 0.65 * smoothstep(0, 0.16, u))
        if is_loop:
            half = half * (0.35 + 0.65 * smoothstep(0, 0.16, 1 - u))
        wide = half * np.maximum(np.abs(np.cos(roll)), 0.34)
        notch = np.zeros_like(u) if is_loop else smoothstep(0.93, 1.0, u) * width * 0.8
        place = spot[:, None] + side[:, None] * wide[:, None, None] * v[None, :, None]
        place = place + along[:, None] * (notch[:, None] * (v - 0.2))[..., None]
        place[..., 2] += (half * np.sin(roll))[:, None] * v + RIBBON_FOLD * width * np.sin(4.2 * v + 9 * u[:, None]) + 3 * np.sin(7 * u)[:, None]
        hem = 1 - 0.28 * np.exp(-((np.abs(v) - 0.84) / 0.07) ** 2)
        shade = hem[None] * (0.55 + 0.45 * smoothstep(0.0, 0.12, u))[:, None]
        cloud.add(place.astype(np.float32), surface_normals(place), tone(SATIN_COLOR) * shade[..., None], SATIN_M, gloss=1.0, thin=0.5)

    @staticmethod
    def _merge(base, parts) -> tuple[np.ndarray, np.ndarray]:
        traits, kind = base
        for pixel, values, kinds in parts:
            near = np.flatnonzero(values[:, DEPTH] > traits[pixel, DEPTH])
            traits[pixel[near]] = values[near]
            kind[pixel[near]] = kinds[near]
        return traits, kind

    def _background(self) -> tuple[np.ndarray, np.ndarray]:
        traits = np.zeros((self.width * self.height, CHANNELS), np.float32)
        traits[:, DEPTH] = FAR
        kind = np.zeros(self.width * self.height, np.uint8)
        return self._merge((traits, kind), [cloud.flatten(self) for cloud in (self._greens(), self._bow())])

    def _gather(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        parts = [bell.build(float(self.swing[index]), float(self.glow[index])).flatten(self) for index, bell in enumerate(self.bells)]
        traits, kind = self._merge(self._background(), parts)
        depth = traits[:, DEPTH].reshape(self.height, self.width)
        around = soft_blur(np.maximum(depth, -70), max(1, round(NOOK_RADIUS * self.k / 1.7))).ravel()
        shown = np.flatnonzero(kind)
        traits = traits[shown]
        traits[:, NOOK] *= 1 - NOOK_DARK * smoothstep(0, NOOK_DEPTH, around[shown] - traits[:, DEPTH])
        return shown, traits, kind

    def _shadow(self, shown: np.ndarray, depth: np.ndarray) -> np.ndarray:
        field = np.full(self.width * self.height, FAR, np.float32)
        field[shown] = depth
        x, y = (shown % self.width).astype(np.float32), (shown // self.width).astype(np.float32)
        dark = np.zeros(len(shown), np.float32)
        for step in SHADOW_STEPS:
            column = np.clip(x + self.light[0] * step * self.k, 0, self.width - 1).astype(np.int64)
            row = np.clip(y + self.light[1] * step * self.k, 0, self.height - 1).astype(np.int64)
            above = field[row * self.width + column] - depth - self.light[2] * step
            dark = np.maximum(dark, np.clip((above - SHADOW_BIAS) / (SHADOW_SOFT + 0.12 * step), 0, 1) * (above < SHADOW_THICK))
        return 1 - (1 - SHADOW_LIGHT) * dark

    def render(self) -> tuple[np.ndarray, np.ndarray]:
        shown, traits, kind = self._gather()
        image = np.zeros((self.width * self.height, 3), np.float32)
        image[shown] = self._shade(shown, traits, kind[shown])
        image, kind = self._swing(image.reshape(self.height, self.width, 3), kind.reshape(self.height, self.width))
        haze = (self._beam() * BEAM_LIGHT * DAYLIGHT * np.where(kind == NONE_M, 1.0, BEAM_FRONT)).astype(np.float32)
        image = image + haze[..., None] * tone(BEAM_COLOR)
        kind = np.where((kind == NONE_M) & (haze > 0.012), BEAM_M, kind).astype(np.uint8)
        self.image, self.kind = image.reshape(-1, 3), kind.reshape(-1)
        self._dust()
        self._shed()
        self._struck()
        self._sparkle()
        return image, kind

    def _shade(self, shown, traits, kind) -> np.ndarray:
        normal, albedo, nook = traits[:, NORMAL], traits[:, ALBEDO], traits[:, NOOK]
        facing = normal @ self.light
        lit = np.clip((facing + DIFFUSE_WRAP) / (1 + DIFFUSE_WRAP), 0, 1) + THIN_LIGHT * traits[:, THIN] * np.clip(0.45 - facing, 0, 1)
        along, across = self._beam_place((shown % self.width - self.shift[0]) / self.k, (shown // self.width - self.shift[1]) / self.k)
        pool = np.exp(-((across - POOL_SHIFT) / POOL_WIDTH) ** 2) / (1 + (np.maximum(along, 0) / POOL_REACH) ** 7)
        power = KEY_LIGHT * DAYLIGHT * (POOL_FLOOR + (1 - POOL_FLOOR) * pool) * self._shadow(shown, traits[:, DEPTH])
        shine = np.clip(normal @ unit(self.light + np.array([0, 0, 1], np.float32)), 0, 1)
        satin = kind == SATIN_M
        gleam = np.where(satin, SATIN_LIGHT * shine ** 24 + SATIN_SHEEN * shine ** 4, traits[:, GLOSS] * shine ** 16)
        limb = np.where(kind == BELL_M, 1 - LIMB_DARK * (1 - np.clip(normal[:, 2], 0, 1)) ** 1.5, 1.0)
        light = (lit * power * (0.35 + 0.65 * nook))[:, None] * tone(KEY_COLOR)
        light += (AMBIENT * (0.70 + 0.30 * DAYLIGHT) * nook)[:, None] * tone(AMBIENT_COLOR)
        light += (FILL_LIGHT * (0.5 + 0.5 * DAYLIGHT) * nook * np.clip(normal @ unit(FILL_DIRECTION), 0, 1))[:, None] * tone(FILL_COLOR)
        x = ((shown % self.width - self.shift[0]) / self.k - EMBER_CENTER[0]) / EMBER_REACH[0]
        y = ((shown // self.width - self.shift[1]) / self.k - EMBER_CENTER[1]) / EMBER_REACH[1]
        light += (EMBER_LIGHT * self.ember * nook * np.exp(-x ** 2 - y ** 2) * (kind != BELL_M))[:, None] * tone(GLOW_COLOR)
        color = albedo * light * limb[:, None]
        color += (gleam * (power + 0.10) * nook)[:, None] * tone(KEY_COLOR) * np.where(satin[:, None], tone(SATIN_SHINE), 1.0)
        return color + (traits[:, GLOW] * limb * (0.4 + 0.6 * nook))[:, None] * tone(GLOW_COLOR) * (0.35 + 0.65 * albedo)

    def _swing(self, image: np.ndarray, kind: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        rows, cols = np.flatnonzero(kind.any(axis=1)), np.flatnonzero(kind.any(axis=0))
        slack = math.ceil(float(np.abs(self.bend).max())) + 2
        top, bottom = max(0, rows[0] - slack), min(self.height, rows[-1] + slack + 1)
        left, right = max(0, cols[0] - slack), min(self.width, cols[-1] + slack + 1)
        y, x = np.arange(top, bottom, dtype=np.float32), np.arange(left, right, dtype=np.float32)
        row, col = (y / self.sway_shrink).astype(np.int64), (x / self.sway_shrink).astype(np.int64)
        fy, fx = (y / self.sway_shrink - row)[:, None, None], (x / self.sway_shrink - col)[None, :, None]
        tall = self.bend[row] * (1 - fy) + self.bend[row + 1] * fy
        move = tall[:, col] * (1 - fx) + tall[:, col + 1] * fx
        sx = np.clip(x[None] - move[..., 0], 0, self.width - 1.01).ravel()
        sy = np.clip(y[:, None] - move[..., 1], 0, self.height - 1.01).ravel()
        ix, iy = sx.astype(np.int64), sy.astype(np.int64)
        fx, fy = (sx - ix)[:, None].astype(np.float32), (sy - iy)[:, None].astype(np.float32)
        base, flat = iy * self.width + ix, image.reshape(-1, 3)
        upper = flat.take(base, axis=0) * (1 - fx) + flat.take(base + 1, axis=0) * fx
        lower = flat.take(base + self.width, axis=0) * (1 - fx) + flat.take(base + self.width + 1, axis=0) * fx
        result, kinds = np.zeros_like(image), np.zeros_like(kind)
        size = (bottom - top, right - left)
        result[top:bottom, left:right] = (upper * (1 - fy) + lower * fy).reshape(*size, 3)
        near = base + (fx[:, 0] > 0.5) + self.width * (fy[:, 0] > 0.5)
        kinds[top:bottom, left:right] = kind.ravel().take(near).reshape(size)
        return result, kinds

    def _spot(self, x: float, y: float, reach: int):
        left, right = max(0, int(x) - reach), min(self.width, int(x) + reach + 1)
        top, bottom = max(0, int(y) - reach), min(self.height, int(y) + reach + 1)
        if left >= right or top >= bottom:
            return None
        dx, dy = np.abs(np.arange(left, right) + 0.5 - x)[None], np.abs(np.arange(top, bottom) + 0.5 - y)[:, None]
        return dx, dy, (np.arange(top, bottom)[:, None] * self.width + np.arange(left, right)).ravel()

    def _dot(self, place, size: float, light: float, color: np.ndarray) -> None:
        x, y = np.asarray(place[:2]) * self.k + self.shift
        size = max(0.75, size * self.k)
        spot = self._spot(x, y, math.ceil(2.5 * size))
        if spot:
            dx, dy, target = spot
            glow = (light * np.exp(-(dx ** 2 + dy ** 2) / size ** 2)).ravel().astype(np.float32)
            self.image[target] += glow[:, None] * color
            self.kind[target[glow > 0.25]] = MOTE_M

    def _dust(self) -> None:
        far = 150 + 720 * self.dust_along
        wave = self.dust_across * DUST_SPREAD * (BEAM_WIDTH + BEAM_SPREAD * far)
        x = BEAM_TOP[0] + self.beam_way[0] * far + self.beam_way[1] * wave
        y = BEAM_TOP[1] + self.beam_way[1] * far - self.beam_way[0] * wave
        light = DUST_LIGHT * self.dust_shine * np.sin(math.pi * self.dust_along) ** 0.6 * (0.25 + 0.75 * DAYLIGHT) * np.exp(-0.25 * self.dust_across ** 2)
        for i in np.flatnonzero(light > 0.06):
            self._dot((x[i], y[i]), self.dust_size[i], float(light[i]), tone(DUST_COLOR))

    def _shed(self) -> None:
        for x, y, size, light in SHED_GRAINS:
            self._dot((x, y), size, light, tone(DUST_COLOR))

    def _struck(self) -> None:
        target = self.tops[STRUCK_BELL, :2]
        self._dot(target, 16.0, 1.1 * STRUCK_GLOW, tone(GLOW_COLOR))
        self._star(*(target * self.k + self.shift), 66.0, STRUCK_GLOW, tone(SPARKLE_COLOR))

    def _sparkle(self) -> None:
        for x, y, reach, light in SPARKLES:
            x, y = np.array((x, y), np.float32) * self.k + self.shift
            row = int(np.clip(y / self.sway_shrink, 0, self.bend.shape[0] - 1))
            col = int(np.clip(x / self.sway_shrink, 0, self.bend.shape[1] - 1))
            self._star(x + self.bend[row, col, 0], y + self.bend[row, col, 1], reach, light, tone(SPARKLE_COLOR))

    def _star(self, x: float, y: float, reach: float, light: float, color: np.ndarray) -> None:
        arm = reach * self.k * (0.45 + 0.55 * light)
        spot = self._spot(x, y, math.ceil(1.5 * arm))
        if not spot:
            return
        dx, dy, target = spot
        thin = max(0.6, SPARKLE_WIDTH * self.k)
        star = np.exp(-(dy / thin) ** 2 - (dx / (0.55 * arm)) ** 2) + np.exp(-(dx / thin) ** 2 - (dy / (0.55 * arm)) ** 2)
        star += 0.8 * np.exp(-(dx ** 2 + dy ** 2) / (2.2 * self.k) ** 2)
        star = (SPARKLE_LIGHT * light * star).ravel().astype(np.float32)
        self.image[target] += star[:, None] * color
        self.kind[target[star > 0.35]] = SPARK_M


def load_font(size: int, bold: bool = False) -> pygame.font.Font:
    return pygame.font.Font(pygame.font.match_font(FONT_NAMES, bold=bold), size)


class Painter:
    def __init__(self, width: int, height: int):
        self.size = (width, height)
        self.k = width / WIDTH
        self.canvas = pygame.Surface(self.size, 0, 32)
        size = max(5, round(CHAR_SIZE * self.k))
        font = load_font(size, BOLD)
        self.cell_w = font.size("0")[0]
        self.cell_h = max(1, round(size * LINE_HEIGHT))
        self.cols, self.rows = width // self.cell_w, height // self.cell_h
        self.grid_size = (self.cols * self.cell_w, self.rows * self.cell_h)
        self.hud_font = load_font(max(11, round(HUD_SIZE * self.k)))
        self.sample = (self.cols * CELL_SAMPLES[0], self.rows * CELL_SAMPLES[1])
        self.scene = Scene(self.sample[0], round(self.sample[0] * self.grid_size[1] / self.grid_size[0]))
        self._build_atlas(font)
        self._build_letters()
        self._build_bloom()

    def _build_atlas(self, font: pygame.font.Font) -> None:
        self.chars = sorted(set(" " + "".join(WORDS.values()) + EDGE_CHARS))
        self.blank = self.chars.index(" ")
        self.atlas = np.zeros((len(self.chars), self.cell_w, self.cell_h), np.uint32)
        shapes = np.zeros((len(self.chars), CELL_SAMPLES[0] * CELL_SAMPLES[1]), np.float32)
        for i, char in enumerate(self.chars):
            cell = pygame.Surface((self.cell_w, self.cell_h), 0, 32)
            glyph = font.render(char, True, (255, 255, 255))
            cell.blit(glyph, (0, (self.cell_h - glyph.get_height()) // 2))
            self.atlas[i] = pygame.surfarray.array3d(cell)[:, :, 0].astype(np.uint32) * 0x010101
            small = pygame.transform.smoothscale(cell, CELL_SAMPLES)
            shapes[i] = pygame.surfarray.array3d(small)[:, :, 0].T.ravel() / 255.0
        self.edge_codes = np.array([self.chars.index(char) for char in dict.fromkeys(EDGE_CHARS)])
        shapes = shapes[self.edge_codes]
        shapes = shapes - shapes.mean(axis=1, keepdims=True)
        self.edge_shapes = (shapes / np.maximum(np.linalg.norm(shapes, axis=1, keepdims=True), 1e-6)).T

    def _build_letters(self) -> None:
        row, col = np.mgrid[0:self.rows, 0:self.cols]
        self.letters = np.full((SPARK_M + 1, self.rows, self.cols), self.blank, np.int64)
        for kind, word in WORDS.items():
            codes = np.array([self.chars.index(char) for char in word])
            self.letters[kind] = codes[(col + 5 * row) % len(word)]

    def _build_bloom(self) -> None:
        self.shrink = max(1, round(BLOOM_SCALE * self.scene.width / WIDTH))
        self.small = tuple(math.ceil(side / self.shrink) for side in (self.scene.height, self.scene.width))
        self.lerp = []
        for full, small in zip((self.scene.height, self.scene.width), self.small):
            place = np.clip((np.arange(full) + 0.5) / self.shrink - 0.5, 0, small - 1)
            low = np.minimum(place.astype(np.int64), small - 2)
            self.lerp.append((low, (place - low).astype(np.float32)))

    def _bloom(self, image: np.ndarray) -> np.ndarray:
        rows, cols = self.small
        padded = np.zeros((rows * self.shrink, cols * self.shrink, 3), np.float32)
        padded[:image.shape[0], :image.shape[1]] = np.minimum(image, BLOOM_CEILING)
        small = padded.reshape(rows, self.shrink, cols, self.shrink, 3).mean(axis=(1, 3))
        peak = small.max(axis=2, keepdims=True)
        bright = small * np.clip((peak - BLOOM_THRESHOLD) / (1 - BLOOM_THRESHOLD), 0, 1)
        glow = sum(gain * soft_blur(bright, max(1, round(radius * self.scene.width / WIDTH * BLOOM_SCALE / self.shrink))) for radius, gain in zip(BLOOM_RADII, BLOOM_GAINS))
        glow = np.maximum(glow * np.array(BLOOM_TINT, np.float32) - 0.003, 0)
        (low, part), (left, share) = self.lerp
        glow = glow[low] * (1 - part)[:, None, None] + glow[low + 1] * part[:, None, None]
        return glow[:, left] * (1 - share)[None, :, None] + glow[:, left + 1] * share[None, :, None]

    def _cells(self, image: np.ndarray, kind: np.ndarray):
        across, down = CELL_SAMPLES
        if image.shape[:2] != self.sample[::-1]:
            surface = pygame.surfarray.make_surface((np.sqrt(np.clip(image / LIGHT_RANGE, 0, 1)) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2))
            surface = pygame.transform.smoothscale(surface, self.sample)
            image = LIGHT_RANGE * (pygame.surfarray.array3d(surface).transpose(1, 0, 2).astype(np.float32) / 255.0) ** 2
        blocks = image.reshape(self.rows, down, self.cols, across, 3).transpose(0, 2, 1, 3, 4)
        row = ((np.arange(self.sample[1]) + 0.5) * kind.shape[0] / self.sample[1]).astype(np.int64)
        col = ((np.arange(self.sample[0]) + 0.5) * kind.shape[1] / self.sample[0]).astype(np.int64)
        kind = kind[row[:, None], col].reshape(self.rows, down, self.cols, across).max(axis=(1, 3))
        return blocks.reshape(self.rows, self.cols, down * across, 3), kind

    def _characters(self, blocks: np.ndarray, kind: np.ndarray):
        color = blocks.mean(axis=2)
        char = np.take_along_axis(self.letters, kind[None].astype(np.int64), axis=0)[0]
        char[color.max(axis=2) < DARKEST_LETTER] = self.blank
        level = np.maximum(color @ LUMA, 1e-4)
        around = box_blur(box_blur(np.pad(level, 1, mode="edge"), 1, 0), 1, 1)[1:-1, 1:-1]
        color = color * np.clip(1 + SHARPNESS * (1 - around / level), 0.65, 1.5)[..., None]
        front = self._expose(color)
        back = front * CELL_FILL
        light = blocks @ LUMA
        low, high = light.min(axis=2), light.max(axis=2)
        edge = np.flatnonzero(((high - low) > np.maximum(EDGE_CONTRAST, EDGE_SHARE * high)).ravel())
        block, light = blocks.reshape(-1, *blocks.shape[2:])[edge], light.reshape(-1, light.shape[2])[edge]
        low, high = low.ravel()[edge, None], high.ravel()[edge, None]
        share = (light - low) / (high - low)
        match = (share - share.mean(axis=1, keepdims=True)) @ self.edge_shapes
        star = kind.ravel()[edge] == SPARK_M
        char.reshape(-1)[edge] = np.where(star, char.ravel()[edge], self.edge_codes[np.argmax(match, axis=1)])
        bright = (block * (share ** 2)[..., None]).sum(axis=1) / (share ** 2).sum(axis=1, keepdims=True)
        dark = (block * ((1 - share) ** 2)[..., None]).sum(axis=1) / ((1 - share) ** 2).sum(axis=1, keepdims=True)
        front.reshape(-1, 3)[edge] = self._expose(bright * EDGE_LIGHT)
        back.reshape(-1, 3)[edge] = self._expose(dark + (block.mean(axis=1) - dark) * EDGE_FILL) * CELL_FILL
        return char, front, back

    @staticmethod
    def _expose(color: np.ndarray) -> np.ndarray:
        gray = (color @ LUMA)[..., None]
        color = np.maximum(gray + (color - gray) * VIVID, 0) * BRIGHTNESS
        peak = np.maximum(color.max(axis=-1, keepdims=True), 1e-6)
        shown = np.where(peak > 0.75, 1 - 0.25 * np.exp(-(np.maximum(peak, 0.75) - 0.75) / 0.25), peak)
        color = color * (shown / peak)
        return color + (shown - color) * 0.35 * smoothstep(1.2, 3.0, peak)

    def _layer(self, color: np.ndarray) -> pygame.Surface:
        pixels = (np.clip(color, 0, 1) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2)
        return pygame.transform.scale(pygame.surfarray.make_surface(pixels), self.grid_size).convert(self.canvas)

    def draw(self) -> pygame.Surface:
        image, kind = self.scene.render()
        glow = self._bloom(image)
        char, front, back = self._characters(*self._cells(image + GLOW_TINT * glow, kind))
        ink = self.atlas[char.T].transpose(0, 2, 1, 3).reshape(self.grid_size)
        mask = pygame.Surface(self.grid_size, 0, 32)
        pygame.surfarray.blit_array(mask, ink)
        letters = self._layer(front)
        letters.blit(mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        pygame.surfarray.blit_array(mask, 0xFFFFFF - ink)
        ground = self._layer(back)
        ground.blit(mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        letters.blit(ground, (0, 0), special_flags=pygame.BLEND_RGB_ADD)
        light = pygame.surfarray.make_surface((np.clip(glow, 0, 1) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2))
        self.canvas.fill(BACKGROUND)
        self.canvas.blit(pygame.transform.smoothscale(light, self.grid_size), (0, 0))
        self.canvas.blit(letters, (0, 0), special_flags=pygame.BLEND_RGB_MAX)
        self._draw_hud(int((char != self.blank).sum()))
        return self.canvas

    def _draw_hud(self, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),
                 (f"bells ringing {len(RINGING):2d}   light {DAYLIGHT:4.0%}", HUD_DIM),
                 (f"letters {letters:,}", HUD_DIM))
        top = self.size[1] - margin - line * len(lines)
        for i, (text, color) in enumerate(lines):
            self.canvas.blit(font.render(text, True, color), (margin, top + i * line))


def show(image: pygame.Surface) -> None:
    desk_w, desk_h = pygame.display.get_desktop_sizes()[0]
    fit = min(1.0, desk_w * 0.95 / image.get_width(), desk_h * 0.88 / image.get_height())
    size = (round(image.get_width() * fit), round(image.get_height() * fit))
    window = pygame.display.set_mode(size)
    window.blit(pygame.transform.smoothscale(image, size), (0, 0))
    pygame.display.flip()
    while True:
        event = pygame.event.wait()
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            return


def main() -> None:
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        pygame.display.set_mode((1, 1), pygame.HIDDEN)
        print("Görsel çiziliyor...")
        image = Painter(WIDTH, HEIGHT).draw()
        path = Path(__file__).with_suffix(".png")
        pygame.image.save(image, str(path))
        print(f"Kaydedildi: {path}")
        pygame.display.set_caption(f"{path.name} - kapatmak için Esc")
        show(image)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
