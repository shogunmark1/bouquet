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

SWARM_SIZE, SWARM_LIGHT = (30.0, 46.0), 1.25
FLUTTER = 4.57  # organza kurdelenin dalgalanma duruşu (radyan)

FRAME_WIDTH = 740.0
CAMERA_CENTER = (346.0, 688.0)
DENSITY = 1.35

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.62
BRIGHTNESS = 1.42
VIVID = 1.20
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

KNOT = (347.0, 733.0, 10.0)
PEACH, CREAM, WHITE = range(3)
FLOWERS = (
    (364, 534, 46, PEACH), (298, 432, 42, PEACH), (352, 374, 40, PEACH), (412, 628, 40, PEACH),
    (446, 522, 34, PEACH), (405, 490, 32, PEACH), (292, 525, 33, PEACH), (284, 620, 31, PEACH),
    (470, 410, 32, PEACH), (143, 473, 31, PEACH), (228, 570, 29, PEACH), (188, 602, 28, PEACH),
    (225, 492, 28, PEACH), (118, 420, 30, PEACH), (122, 370, 22, PEACH), (410, 352, 28, PEACH),
    (272, 372, 29, PEACH), (396, 268, 30, PEACH), (445, 448, 30, PEACH), (155, 536, 26, PEACH),
    (527, 372, 25, PEACH), (548, 566, 29, PEACH), (577, 630, 20, PEACH), (482, 362, 27, PEACH),
    (330, 293, 25, PEACH), (243, 296, 24, PEACH), (455, 291, 13, PEACH), (405, 300, 16, PEACH),
    (82, 543, 18, PEACH), (598, 494, 15, PEACH), (347, 250, 14, PEACH), (330, 480, 26, PEACH),
    (350, 440, 28, PEACH), (180, 440, 24, PEACH), (440, 580, 26, PEACH), (340, 585, 24, PEACH),
    (212, 366, 38, CREAM), (488, 470, 37, CREAM), (556, 452, 30, CREAM), (446, 322, 27, CREAM),
    (530, 506, 25, CREAM), (172, 382, 22, CREAM), (308, 330, 24, CREAM), (395, 410, 28, CREAM),
    (520, 420, 24, CREAM), (360, 322, 22, CREAM), (250, 420, 25, CREAM), (153, 597, 18, CREAM),
    (172, 405, 21, WHITE), (200, 446, 25, WHITE), (384, 450, 27, WHITE), (338, 470, 20, WHITE),
    (256, 462, 22, WHITE), (232, 527, 23, WHITE), (323, 596, 27, WHITE), (498, 632, 25, WHITE),
    (495, 570, 23, WHITE), (99, 502, 21, WHITE), (120, 578, 13, WHITE), (276, 244, 15, WHITE),
    (406, 566, 20, WHITE), (272, 276, 17, WHITE), (526, 338, 18, WHITE), (430, 395, 19, WHITE),
)
DOME_CENTER, DOME_REACH, DOME_DEPTH = (346.0, 455.0), (310.0, 250.0), 120.0
FOOT_REACH, FOOT_HEIGHT = (268.0, 402.0), (915.0, 1004.0)
STEM_RADIUS = 2.5

PETAL_ROWS = {
    PEACH: ((8, 1.20, 6.0, 0.0, 0.33), (7, 0.90, 20.0, 2.5, 0.30), (5, 0.58, 40.0, 5.0, 0.25)),
    CREAM: ((7, 1.20, 8.0, 0.0, 0.37), (6, 0.88, 24.0, 3.0, 0.33), (5, 0.55, 46.0, 5.0, 0.25)),
    WHITE: ((6, 1.20, 8.0, 0.0, 0.44), (5, 0.76, 32.0, 3.0, 0.34)),
}
PETAL_COLORS = {
    PEACH: ((224, 130, 84), (255, 208, 172)),
    CREAM: ((236, 164, 92), (255, 224, 188)),
    WHITE: ((222, 208, 180), (252, 248, 244)),
}
PETAL_CURL, PETAL_CUP, PETAL_GROOVE, PETAL_RAG = -16.0, 0.34, 0.045, 0.13
ANTHERS, ANTHER_SIZE, ANTHER_COLOR = 15, 0.052, (255, 206, 96)
GRID = (13, 11)
STEM_COLOR, CUT_COLOR = (84, 104, 54), (148, 160, 96)

LEFT_BOW = (((334, 716), (330, 729), (334, 742)), ((291, 668), (283, 710), (290, 752)),
             ((248, 643), (233, 700), (236, 763)), ((215, 642), (181, 694), (190, 754)))
LEFT_BACK = (((334, 718), (331, 730), (335, 740)), ((292, 684), (282, 716), (288, 744)),
             ((250, 662), (232, 706), (228, 750)), ((216, 644), (203, 696), (186, 746)))
RIGHT_BOW = (((360, 716), (364, 729), (360, 744)), ((405, 689), (413, 730), (407, 768)),
              ((456, 670), (470, 724), (462, 788)), ((500, 676), (515, 726), (500, 784)))
RIGHT_BACK = (((360, 718), (363, 730), (360, 742)), ((404, 700), (412, 732), (406, 758)),
              ((454, 688), (468, 728), (466, 774)), ((498, 676), (494, 730), (503, 780)))
LEFT_TAIL = (((330, 744), (337, 748), (344, 750)), ((284, 806), (303, 815), (326, 820)),
             ((238, 880), (257, 885), (280, 890)), ((229, 950), (249, 954), (270, 946)),
             ((262, 1014), (279, 1000), (296, 982)), ((310, 1062), (324, 1038), (337, 1014)))
RIGHT_TAIL = (((350, 744), (358, 747), (366, 744)), ((362, 812), (382, 811), (402, 800)),
              ((392, 884), (413, 880), (434, 868)), ((411, 964), (433, 960), (456, 950)),
              ((411, 1054), (434, 1056), (459, 1046)), ((386, 1146), (408, 1154), (430, 1161)))
SHEETS = ((LEFT_BACK, 20, -10, True), (RIGHT_BACK, 20, -10, True), (LEFT_TAIL, 30, 8, False),
          (RIGHT_TAIL, 34, 8, False), (LEFT_BOW, 44, 20, True), (RIGHT_BOW, 44, 20, True))
KNOT_SIZE, KNOT_DEPTH = (17.0, 20.0, 14.0), 50.0
ORGANZA_COLOR, KNOT_COLOR = (246, 224, 204), (236, 176, 124)
ORGANZA_ALPHA, HEM_ALPHA, ORGANZA_FOLD = 0.24, 0.80, 4.2
ORGANZA_SHINE, ORGANZA_COOL = 0.85, 0.40
RUN_AT, RUN_WIDTH, RUN_LIGHT = 0.836, 0.085, 1.5  # organzadaki parlak bandın yeri

# kelebekler: (konum, boyut, baş yönü, sırt yönü, renk tonu, kanat açıklığı (radyan), uçuyor mu)
BUTTERFLIES = (
    ((203, 297, 60), 112, (0.30, -0.95, 0.10), (-0.96, -0.18, 0.20), 0.0, 0.200, False),
    ((508, 318, 70), 116, (-0.34, -0.92, 0.20), (0.90, -0.42, 0.10), 1.0, 0.737, False),
    ((282.83, 647.27, 146.27), 92, (-0.9472, -0.3136, -0.0670), (0.2370, -0.8006, 0.5504), 0.55, 1.052, True),
    ((98, 634, 60), 78, (0.22, -0.95, 0.10), (-0.94, -0.10, 0.30), 0.35, 0.713, False),
    ((612, 548, 70), 58, (-0.42, -0.88, 0.10), (0.86, -0.36, 0.30), 1.0, 0.563, False),
    ((66, 462, 20), 50, (0.55, -0.82, 0.10), (-0.80, -0.50, 0.30), 0.2, 0.397, False),
)
PERCH_STEMS = (3, 4, 5)
WING_VEINS = ((0.08, 0.22, 0.35, 0.48, 0.61, 0.74, 0.88), (0.10, 0.25, 0.40, 0.55, 0.70, 0.86))
FORE_WING = ((0.04, 0.10), (0.30, 0.46), (0.62, 0.80), (0.86, 0.97), (0.98, 0.95), (1.00, 0.80),
             (0.92, 0.58), (0.83, 0.36), (0.72, 0.14), (0.40, 0.00), (0.05, -0.03))
HIND_WING = ((0.06, 0.06), (0.38, 0.16), (0.66, 0.12), (0.82, -0.08), (0.83, -0.32), (0.70, -0.54),
             (0.50, -0.67), (0.31, -0.66), (0.15, -0.46), (0.05, -0.12))
WING_HEART, WING_WARM, WING_COOL = (255, 196, 124), (255, 214, 168), (206, 214, 236)
WING_ALPHA, WING_LIGHT, VEIN_WIDTH = 0.42, 1.30, 1.60
BODY_COLOR = (128, 84, 48)
BUTTERFLY_LIGHT, BUTTERFLY_REACH = 0.75, 85.0
SPECKS, TRAIL_DOTS, TRAIL_LIGHT = 330, 46, 1.5
# uçan kelebeğin arkasında kalan ışık izi: (x, y, z, parlaklık)
TRAIL = ((282.8, 649.0, 146.3, 1.0), (373.6, 648.2, 149.3, 1.0), (459.2, 650.2, 137.7, 1.0), (531.5, 645.5, 113.9, 1.0),
         (584.9, 623.5, 81.8, 1.0), (617.5, 583.2, 45.6, 1.0), (630.4, 532.9, 9.2, 1.0), (620.2, 473.0, -7.9, 0.80),
         (600.7, 433.9, 11.4, 0.43), (591.9, 423.8, 47.2, 0.09))

# kubbeden havalanmış küçük kelebekler: (x, y, boyut, kanat açıklığı, görünürlük, baş eğimi, yön)
FREED = (
    (25.7, 186.0, 36.3, 1.269, 0.791, -1.148, 1), (548.5, 493.0, 35.0, 0.883, 1.000, 0.025, -1),
    (328.8, 89.2, 28.2, 0.485, 1.000, -0.281, -1), (490.1, 127.6, 34.4, 0.688, 1.000, -0.165, -1),
    (288.5, 394.8, 35.3, 0.919, 0.972, -0.206, -1), (401.4, 111.9, 35.3, 1.232, 1.000, 0.009, -1),
    (645.0, 225.2, 27.2, 0.473, 1.000, 0.552, -1), (22.4, 368.4, 29.3, 1.448, 1.000, -0.441, -1),
    (668.6, 410.2, 31.6, 1.032, 0.979, 0.279, 1), (144.6, 191.9, 33.7, 0.706, 0.441, -0.497, -1),
    (220.9, 12.0, 31.2, 1.452, 0.594, -0.231, -1), (217.8, 327.4, 37.5, 0.284, 1.000, -0.641, -1),
    (563.3, 247.9, 33.5, 1.376, 1.000, 0.633, 1), (41.6, 178.4, 33.0, 0.235, 1.000, -0.196, 1),
)

LIGHT = (0.3381, -0.6639, 0.6670)
KEY_LIGHT, DIFFUSE_WRAP = 1.24, 0.12
KEY_COLOR = (255, 232, 208)
FILL_DIRECTION, FILL_LIGHT, FILL_COLOR = (-0.80, -0.20, 0.55), 0.30, (176, 194, 240)
AMBIENT, AMBIENT_COLOR = 0.18, (255, 216, 180)
THIN_LIGHT = 0.34
GLOW_COLOR = (255, 190, 104)
SHADOW_STEPS = (3, 6, 10, 15, 21, 28, 37, 48, 62)
SHADOW_BIAS, SHADOW_SOFT, SHADOW_THICK = 1.2, 5.0, 60.0
SHADOW_LIGHT = 0.42
NOOK_RADIUS, NOOK_DEPTH, NOOK_DARK = 5.5, 20.0, 0.80

SWAY, TAIL_SWAY = 4.2, 10.0
SWAY_REACH = 80.0
STARS, STAR_LIGHT, STAR_SIZE = 420, (0.45, 2.4), (0.8, 2.3)
STAR_COLORS = ((255, 238, 214), (255, 206, 146), (206, 220, 255))
DUST, DUST_LIGHT, DUST_RISE = 60, 0.9, (60.0, 200.0)
DUST_COLOR = (255, 204, 126)
DRIFT_SIZE, DRIFT_LIGHT = (15.0, 25.0), 0.75
# havada süzülen yapraklar: ((x, y), dönüş açıları (radyan), boyut)
DRIFTERS = (
    ((424.7, 1114.9), (0.28, 3.41, 0.91), 22.4), ((154.8, 1189.5), (1.87, 5.12, 0.74), 21.0),
    ((519.2, 1348.2), (0.03, 4.05, 5.21), 15.1), ((279.0, 34.8), (4.90, 3.22, 3.59), 17.6),
    ((-41.8, 135.1), (5.90, 2.74, 2.64), 18.5), ((11.8, 245.6), (2.48, 3.43, 1.03), 18.0),
    ((336.6, 394.7), (4.90, 3.03, 4.32), 18.7), ((427.3, 421.1), (2.99, 6.11, 2.54), 21.1),
    ((682.7, 573.0), (4.09, 4.55, 2.18), 15.5), ((98.9, 684.2), (2.09, 1.21, 3.83), 17.3),
    ((624.7, 811.6), (0.93, 0.46, 0.42), 22.5), ((610.3, 902.4), (0.04, 3.02, 1.63), 24.3),
)
SPARKLES = 54
SPARKLE_REACH = (13.0, 36.0)
SPARKLE_WIDTH = 1.15
SPARKLE_LIGHT = 3.0
SPARKLE_SHARPNESS = 7.0
SPARKLE_COLOR = (255, 236, 204)

BLOOM_SCALE = 4
BLOOM_RADII = (2, 6, 18)
BLOOM_GAINS = (0.20, 0.16, 0.12)
BLOOM_THRESHOLD = 0.40
BLOOM_CEILING = 1.0
BLOOM_TINT = (1.0, 0.82, 0.58)

NONE_M, PETAL_M, POLLEN_M, STEM_M, ORGANZA_M, WING_M, DUST_M, SPARK_M = range(8)
WORDS = {
    PETAL_M: "blossom",
    POLLEN_M: "pollen",
    STEM_M: "stem",
    ORGANZA_M: "organza",
    WING_M: "butterfly",
    DUST_M: "\u00b7*",
    SPARK_M: "*+\u00b7",
}
EDGE_CHARS = "/\\|_-=()[]<>^v~'`\",.:;+*LJTYV7rjilcoxzbdpq"
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
NORMAL, ALBEDO = slice(0, 3), slice(3, 6)
GLOSS, GLOW, DEPTH, NOOK, THIN = 6, 7, 8, 9, 10
CHANNELS = 11
FAR = -190.0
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


def patch(rows, u: np.ndarray, v: np.ndarray) -> np.ndarray:
    return spline(np.stack([spline(row, 0.5 + 0.5 * v) for row in rows]), u)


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


def stretch(count: int, fine: int) -> np.ndarray:
    place = np.linspace(0, count - 1, fine)
    low = np.minimum(place.astype(np.int64), count - 2)
    table = np.zeros((fine, count), np.float32)
    table[np.arange(fine), low] = 1 - (place - low)
    table[np.arange(fine), low + 1] = place - low
    return table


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


def add_tube(cloud: Cloud, line: np.ndarray, radius: np.ndarray, color: np.ndarray, density: float, rng: np.random.Generator) -> None:
    v = np.linspace(-1, 1, math.ceil(2 * float(radius.max()) * density) + 2, dtype=np.float32)
    along = unit(np.gradient(line, axis=0))
    side = unit(np.cross(along, np.array([0, 0, 1], np.float32)))
    front = np.cross(side, along)
    front = front * np.where(front[:, 2:] < 0, -1, 1)
    normal = side[:, None] * v[None, :, None] + front[:, None] * np.sqrt(1 - v ** 2)[None, :, None]
    grain = 1 + 0.16 * np.interp(v, np.linspace(-1, 1, 7), rng.uniform(-1, 1, 7))
    cloud.add(line[:, None] + normal * radius[:, None, None], normal, color[:, None] * grain[None, :, None], STEM_M, gloss=0.22)


class Blossom:
    def __init__(self, size: float, sort: int, light: float, rng: np.random.Generator, density: float):
        self.size, self.light = size, light
        rows = []
        for count, length, rise, lift, width in PETAL_ROWS[sort]:
            turn = (np.arange(count) + rng.uniform(-0.16, 0.16, count)) / count * TAU + rng.uniform(0, TAU)
            rows.append(np.stack([turn, length * rng.uniform(0.88, 1.06, count), rise + rng.normal(0, 6, count),
                                  np.full(count, lift * size / 40), width * rng.uniform(0.90, 1.12, count),
                                  PETAL_CURL + rng.normal(0, 14, count), rng.uniform(0, TAU, count)], -1))
        self.petals = np.concatenate(rows).astype(np.float32)
        fine = (math.ceil(size * density * 1.2) + 4, math.ceil(2.3 * size * float(self.petals[:, 4].max()) * density) + 4)
        self.down, self.across = (stretch(count, steps) for count, steps in zip(GRID, fine))
        self._paint(fine, sort, rng)
        self._seed_heart(rng, density)

    def _paint(self, fine, sort: int, rng: np.random.Generator) -> None:
        count = len(self.petals)
        veins = rng.uniform(-1, 1, (count, 1, 9)).astype(np.float32) @ stretch(9, fine[1]).T
        u = np.linspace(0, 1, fine[0], dtype=np.float32)[None, :, None]
        shade = (1 + 0.13 * veins * (1 - 0.5 * u)) * rng.uniform(0.80, 1.05, (count, 1, 1)).astype(np.float32)
        base, edge = (tone(color) for color in PETAL_COLORS[sort])
        rim = 1 - 0.20 * np.linspace(-1, 1, fine[1], dtype=np.float32) ** 6
        self.color = mix(base, edge, np.broadcast_to(smoothstep(0.02, 0.70, u), shade.shape)) * (shade * rim)[..., None] * self.light
        self.nook = np.broadcast_to(0.40 + 0.60 * smoothstep(0.0, 0.55, u), shade.shape)

    def _seed_heart(self, rng: np.random.Generator, density: float) -> None:
        share, turn = np.sqrt(rng.random(ANTHERS)), np.arange(ANTHERS) * 2.39996
        reach = 0.17 * self.size * share
        rise = self.size * (0.16 + 0.10 * rng.random(ANTHERS))
        self.anther = np.stack([reach * np.cos(turn), reach * np.sin(turn), rise], -1).astype(np.float32)[:, None]
        radius = max(1.4, ANTHER_SIZE * self.size)
        side = np.linspace(-1, 1, math.ceil(2 * radius * density) + 2, dtype=np.float32)
        x, y = (axis.ravel() for axis in np.meshgrid(side, side))
        inside = x ** 2 + y ** 2 <= 1
        self.bead = np.stack([x, y, np.sqrt(np.clip(1 - x ** 2 - y ** 2, 0, 1))], -1)[inside]
        self.bead_radius = radius

    def build(self, place, axis) -> Cloud:
        side = unit(np.cross(np.array([0.0, 1.0, 0.02], np.float32), axis))
        basis = np.stack([side, np.cross(axis, side), axis]).astype(np.float32)
        turn, length, rise, lift, wide, curl, ripple = (column[:, None] for column in self.petals.T)
        u, v = np.linspace(0, 1, GRID[0], dtype=np.float32)[None], np.linspace(-1, 1, GRID[1], dtype=np.float32)
        bend = np.radians(rise + curl * u ** 1.5)
        step = np.diff(u, axis=1, prepend=0)
        reach = self.size * length
        out = 0.07 * self.size + reach * np.cumsum(np.cos(bend) * step, axis=1)
        up = lift + reach * np.cumsum(np.sin(bend) * step, axis=1)
        up = lift + reach * np.cumsum(np.sin(bend) * step, axis=1)
        tip = np.sqrt(np.clip(1 - np.clip((u - 0.66) / 0.34, 0, 1) ** 2.6, 0, 1))
        half = self.size * wide * (0.28 + 0.78 * smoothstep(0, 0.66, u)) * (0.12 + 0.88 * tip)
        wave = np.sin(3.2 * v + ripple[..., None]) * u[..., None] ** 2
        relief = half[..., None] * (PETAL_CUP * v ** 2 + PETAL_GROOVE * np.cos(2.6 * math.pi * v)) + 0.055 * self.size * wave
        rag = PETAL_RAG * reach[..., None] * (0.5 - 0.5 * np.cos(3 * math.pi * v + 0.6 * np.sin(ripple[..., None]))) * u[..., None] ** 7
        radial = out[..., None] - np.sin(bend)[..., None] * relief - np.cos(bend)[..., None] * rag
        height = up[..., None] + np.cos(bend)[..., None] * relief
        c, s, shift = np.cos(turn)[..., None], np.sin(turn)[..., None], half[..., None] * v
        spot = (np.stack([radial * c - shift * s, radial * s + shift * c, height], -1) @ basis + place).astype(np.float32)
        coarse = np.concatenate([spot, surface_normals(spot)], -1).transpose(0, 3, 1, 2)
        fine = np.matmul(np.matmul(self.down, coarse), self.across.T).transpose(0, 2, 3, 1)
        cloud = Cloud()
        cloud.add(fine[..., :3], fine[..., 3:], self.color, PETAL_M, gloss=0.14, nook=self.nook, thin=1.0)
        bead = self.anther + self.bead[None] * self.bead_radius
        shade = (0.45 + 0.55 * self.bead[:, 2])[None, :, None] * np.ones((ANTHERS, 1, 1))
        cloud.add(bead @ basis + place, unit(self.bead @ basis)[None], tone(ANTHER_COLOR) * shade * self.light, POLLEN_M, gloss=0.2, glow=0.12)
        return cloud


class Wings:
    def __init__(self, size: float, density: float):
        self.size = size
        self.parts = [self._wing(rows, veins, size * density) for rows, veins in zip((HIND_WING, FORE_WING), WING_VEINS[::-1])]

    def _wing(self, rows, veins, scale: float):
        t = np.linspace(0, 1, math.ceil(1.9 * scale) + 8, dtype=np.float32)
        r = np.linspace(0.02, 1, math.ceil(1.35 * scale) + 5, dtype=np.float32)[:, None]
        root = np.array([0.02, 0.02], np.float32)
        outline = spline(rows, t) - root
        reach = np.linalg.norm(outline, axis=1)
        scallop = 1 - 0.028 * np.abs(np.sin(math.pi * len(veins) * t)) * smoothstep(0.1, 0.3, t)
        place = root + r[..., None] * (outline * scallop[:, None])[None]
        span = np.linalg.norm(np.gradient(outline, axis=0), axis=1) / (t[1] - t[0])
        thin = VEIN_WIDTH / self.size
        line = np.zeros((len(r), len(t)), np.float32)
        for spot in veins:
            curve = spot + 0.035 * np.sin(math.pi * r)
            line = np.maximum(line, np.exp(-((t - curve) * r * span / thin) ** 2) * smoothstep(0.04, 0.20, r))
        cell = 0.52 + 0.05 * np.sin(3 * math.pi * t)
        line = np.maximum(line, 0.8 * np.exp(-((r - cell) * reach / thin) ** 2) * (np.abs(t - 0.5) < 0.40))
        rim = np.exp(-((1 - r) * reach / (1.5 * thin)) ** 2)
        band = smoothstep(0.70, 0.84, r) * (1 - smoothstep(0.90, 0.96, r))
        spots = np.exp(-((r - 0.87) * reach / (2.2 * thin)) ** 2) * np.clip(np.sin(math.pi * (len(veins) + 1) * t), 0, 1) ** 4
        bright = 0.48 + 0.85 * line + 0.70 * rim - 0.20 * band + 0.55 * spots + 0.45 * np.exp(-(r / 0.28) ** 2)
        alpha = np.clip(WING_ALPHA + 0.40 * line + 0.45 * rim + 0.10 * band + 0.25 * np.exp(-(r / 0.35) ** 2), 0, 0.95)
        share = np.broadcast_to(smoothstep(0.10, 0.85, r), line.shape)
        return tuple(part.reshape(math.prod(line.shape), -1).astype(np.float32) for part in (place, bright, alpha, share))


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.shift = np.array([width / 2, height / 2], np.float32) - np.array(CAMERA_CENTER, np.float32) * self.k
        self.density = self.k * DENSITY
        self.owner = np.zeros(width * height, np.int64)
        self.light = unit(LIGHT)
        self._plant(np.random.default_rng((SEED, 1)))
        self._build_wings(np.random.default_rng((SEED, 2)))
        self._build_sway(np.random.default_rng((SEED, 3)))
        self._build_sky(np.random.default_rng((SEED, 4)))
        self._build_sparkles(np.random.default_rng((SEED, 5)))

    def _plant(self, rng: np.random.Generator) -> None:
        flat = np.array([flower[:2] for flower in FLOWERS], np.float32)
        size = np.array([flower[2] for flower in FLOWERS], np.float32)
        away = (flat - DOME_CENTER) / DOME_REACH
        depth = DOME_DEPTH * np.sqrt(np.clip(1 - (away ** 2).sum(axis=1), 0.02, 1)) + 1.1 * size + rng.uniform(-16, 16, len(flat)) - 60
        self.place = np.column_stack([flat, depth]).astype(np.float32)
        lean = np.column_stack([0.75 * away[:, 0], 0.62 * away[:, 1] - 0.20, np.full(len(flat), 0.85)])
        self.axis = unit(lean + rng.normal(0, 0.16, lean.shape))
        light = 0.72 + 0.28 * smoothstep(-10, 70, depth)
        self.blossoms = [Blossom(flower[2], flower[3], light[i], np.random.default_rng((SEED, 100 + i)), self.density) for i, flower in enumerate(FLOWERS)]
        rng.random(len(FLOWERS))  # kullanılmayan çekiliş: sapların biçimi bu rastgele sıraya bağlı
        heads = [*(self.place - 0.10 * size[:, None] * self.axis), *(np.array(BUTTERFLIES[i][0], np.float32) - (0, 0, 20) for i in PERCH_STEMS)]
        ways = [*self.axis, *(unit((np.sign(BUTTERFLIES[i][0][0] - KNOT[0]), -0.1, 0.1)) for i in PERCH_STEMS)]
        self.stems = [self._stem(np.asarray(head), np.asarray(way), rng) for head, way in zip(heads, ways)]

    def _stem(self, head: np.ndarray, axis: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        knot = np.array(KNOT, np.float32)
        away = head - knot
        tie = knot + np.array([np.clip(0.055 * away[0], -13, 13), rng.uniform(-6, 6), rng.uniform(-9, 9)], np.float32)
        foot = np.clip(knot[0] - 8 - 0.20 * away[0] + rng.normal(0, 24), *FOOT_REACH)
        base = np.array([foot, rng.uniform(*FOOT_HEIGHT) - 0.35 * abs(foot - 345), rng.uniform(-9, 12)], np.float32)
        neck = head - 0.28 * np.linalg.norm(away) * unit(0.45 * axis + 0.75 * unit(away))
        neck[2] -= 18
        return spline(np.stack([base, 0.5 * (base + tie), tie, 0.5 * (tie + neck) + (0, 4, 0), neck, head]), np.linspace(0, 1, 64))

    def _build_wings(self, rng: np.random.Generator) -> None:
        self.little = Wings(0.5 * sum(SWARM_SIZE), self.density)
        self.large = [Wings(size, self.density) for _, size, *_ in BUTTERFLIES]
        self.specks = rng.normal(0, 1, (SPECKS, 3))

    def _build_sway(self, rng: np.random.Generator) -> None:
        # her nokta: (x, y, eğilme miktarı, eğilme açısı (radyan))
        anchors = [(x, y, SWAY, 4.57) for x, y, *_ in FLOWERS]
        anchors += [(KNOT[0], KNOT[1], 0.0, 4.57)] * 4 + [(210, 700, 1.8, 4.57), (485, 730, 1.8, 4.57), (340, 860, 1.0, 4.57), (340, 980, 0.6, 4.57)]
        anchors += [(250, 930, 0.6 * TAIL_SWAY, 3.77), (325, 1040, TAIL_SWAY, 3.37), (433, 960, 0.6 * TAIL_SWAY, 3.57), (415, 1120, TAIL_SWAY, 2.97)]
        anchors = np.array(anchors, np.float32)
        self.sway_shrink = 8
        rows, cols = (math.ceil(side / self.sway_shrink) + 1 for side in (self.height, self.width))
        x = (np.arange(cols) * self.sway_shrink - self.shift[0]) / self.k
        y = (np.arange(rows) * self.sway_shrink - self.shift[1]) / self.k
        far = (x[None, :, None] - anchors[:, 0]) ** 2 + (y[:, None, None] - anchors[:, 1]) ** 2
        weight = np.exp(-far / SWAY_REACH ** 2)
        self.sway_weight = (weight / (weight.sum(axis=2, keepdims=True) + 0.02)).astype(np.float32)
        lean = anchors[:, 3] - rng.uniform(-0.5, 0.5, len(anchors))
        across = anchors[:, 2] * (np.sin(lean) + 0.35 * np.sin(2 * lean + 0.8))
        wind = np.stack([across, 0.32 * anchors[:, 2] * np.sin(2 * lean + 1.9)], -1).astype(np.float32)
        self.bend = (self.sway_weight @ wind) * self.k

    def _build_sky(self, rng: np.random.Generator) -> None:
        self.star_place = CAMERA_CENTER + rng.uniform(-0.5, 0.5, (STARS, 2)) * (1.8 * FRAME_WIDTH, 1.8 * FRAME_WIDTH)
        share = rng.random(STARS) ** 4
        self.star_light = STAR_LIGHT[0] + (STAR_LIGHT[1] - STAR_LIGHT[0]) * share
        self.star_size = STAR_SIZE[0] + (STAR_SIZE[1] - STAR_SIZE[0]) * share
        self.star_color = np.array([tone(color) for color in STAR_COLORS])[rng.integers(0, 3, STARS)]
        self.star_light *= 0.55 + 0.45 * np.cos(TAU * rng.random(STARS))
        base = self.place[rng.integers(0, len(FLOWERS), DUST), :2] + rng.normal(0, 34, (DUST, 2))
        rise = rng.random(DUST)
        self.dust_light = DUST_LIGHT * np.sin(math.pi * rise) ** 1.5
        self.dust_place = base + np.column_stack([rng.uniform(-28, 28, DUST), -rng.uniform(*DUST_RISE, DUST) * (rise - 0.2)])
        size = np.array([drifter[2] for drifter in DRIFTERS], np.float32)
        u = np.linspace(0, 1, math.ceil(1.6 * DRIFT_SIZE[1] * self.density), dtype=np.float32)[:, None]
        v = np.linspace(-1, 1, math.ceil(1.1 * DRIFT_SIZE[1] * self.density), dtype=np.float32)[None]
        half = 0.36 * (0.30 + 0.75 * smoothstep(0, 0.6, u)) * np.sqrt(np.clip(1 - np.clip((u - 0.6) / 0.4, 0, 1) ** 2.4, 0, 1))
        shape = np.stack([half * v, (u - 0.5) * np.ones_like(v), 0.6 * (u - 0.5) ** 2 + 0.6 * half * v ** 2], -1)
        self.drift_shape = (shape[None] * size[:, None, None, None]).astype(np.float32)

    def _build_sparkles(self, rng: np.random.Generator) -> None:
        spots = []
        for number in range(SPARKLES):
            if number % 3 == 2:
                rows = SHEETS[rng.integers(2, len(SHEETS))][0]
                spots.append(patch(rows, np.array([rng.uniform(0.25, 1)]), np.array([rng.uniform(-0.9, 0.9)]))[0, 0])
                continue
            place, size = self.place[rng.integers(len(FLOWERS))], FLOWERS[number % len(FLOWERS)][2]
            angle = rng.uniform(0, TAU)
            spots.append(place[:2] + size * rng.uniform(0.6, 1.3) * np.array([math.cos(angle), math.sin(angle)]))
        self.sparkle_place = np.array(spots, np.float32)
        self.sparkle_light = (0.5 + 0.5 * np.cos(TAU * rng.random(SPARKLES))) ** SPARKLE_SHARPNESS
        self.sparkle_reach = SPARKLE_REACH[0] + (SPARKLE_REACH[1] - SPARKLE_REACH[0]) * rng.random(SPARKLES) ** 1.6

    def _greens(self) -> Cloud:
        cloud = Cloud()
        for number, line in enumerate(self.stems):
            grain = np.random.default_rng((SEED, 300 + number))
            t = np.linspace(0, 1, math.ceil(780 * self.density))
            radius = STEM_RADIUS * (1.15 - 0.42 * t).astype(np.float32)
            color = mix(tone(CUT_COLOR), tone(STEM_COLOR), smoothstep(0.0, 0.04, t)) * (0.62 + 0.45 * grain.random())
            add_tube(cloud, spline(line, t), radius, color, self.density, grain)
        return cloud

    def _gather(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        parts = [blossom.build(self.place[index], self.axis[index]).flatten(self) for index, blossom in enumerate(self.blossoms)]
        parts.append(self._greens().flatten(self))
        traits = np.zeros((self.width * self.height, CHANNELS), np.float32)
        traits[:, DEPTH] = FAR
        kind = np.zeros(self.width * self.height, np.uint8)
        for pixel, values, kinds in parts:
            near = np.flatnonzero(values[:, DEPTH] > traits[pixel, DEPTH])
            traits[pixel[near]] = values[near]
            kind[pixel[near]] = kinds[near]
        depth = traits[:, DEPTH].reshape(self.height, self.width)
        around = soft_blur(np.maximum(depth, -90), max(1, round(NOOK_RADIUS * self.k / 1.7))).ravel()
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

    def render(self) -> tuple[np.ndarray, np.ndarray, int]:
        shown, traits, kind = self._gather()
        self.image, self.kind = np.zeros((self.width * self.height, 3), np.float32), kind.copy()
        if len(shown):
            self.image[shown] = self._shade(shown, traits)
        self._ribbon()
        image, kind = self._swing(self.image.reshape(self.height, self.width, 3), self.kind.reshape(self.height, self.width))
        self.image, self.kind = image.reshape(-1, 3), kind.reshape(-1)
        self._sky()
        self._drift()
        aloft = self._release() + self._butterflies()
        self._sparkle()
        return image, kind, aloft

    def _shade(self, shown, traits) -> np.ndarray:
        normal, albedo, nook = traits[:, NORMAL], traits[:, ALBEDO], traits[:, NOOK]
        facing = normal @ self.light
        lit = np.clip((facing + DIFFUSE_WRAP) / (1 + DIFFUSE_WRAP), 0, 1) + THIN_LIGHT * traits[:, THIN] * np.clip(0.35 - facing, 0, 1)
        power = KEY_LIGHT * self._shadow(shown, traits[:, DEPTH])
        x, y = (shown % self.width - self.shift[0]) / self.k, (shown // self.width - self.shift[1]) / self.k
        power = power * (0.84 + 0.22 * smoothstep(200, 560, x - 0.3 * (y - 450)))
        shine = np.clip(normal @ unit(self.light + np.array([0, 0, 1], np.float32)), 0, 1)
        light = (lit * power * (0.35 + 0.65 * nook))[:, None] * tone(KEY_COLOR)
        light += (AMBIENT * nook)[:, None] * tone(AMBIENT_COLOR)
        light += (FILL_LIGHT * nook * np.clip(normal @ unit(FILL_DIRECTION), 0, 1))[:, None] * tone(FILL_COLOR)
        glow = np.zeros(len(shown), np.float32)
        for place, _, _, _, _, _, flying in BUTTERFLIES:
            if flying:
                front = 0.35 + 0.65 * float(smoothstep(-60, 60, place[2]))
                glow += BUTTERFLY_LIGHT * front * np.exp(-((x - place[0]) ** 2 + (y - place[1]) ** 2) / BUTTERFLY_REACH ** 2)
        light += (glow * (0.3 + 0.7 * nook) * (0.25 + 0.75 * traits[:, THIN]))[:, None] * tone(GLOW_COLOR)
        color = albedo * light + (traits[:, GLOSS] * shine ** 14 * power * nook)[:, None] * tone(KEY_COLOR)
        return color + traits[:, GLOW][:, None] * tone(GLOW_COLOR)

    def _ribbon(self) -> None:
        for number, (rows, depth, bulge, is_loop) in enumerate(SHEETS):
            self._veil(self._sheet(rows, depth, bulge, is_loop, np.random.default_rng((SEED, 90 + number))))
        angle = np.linspace(0, math.pi, math.ceil(60 * self.density), dtype=np.float32)
        tall = np.linspace(-1, 1, math.ceil(54 * self.density), dtype=np.float32)[:, None]
        ring = np.sqrt(np.clip(1 - np.abs(tall) ** 2.6, 0, 1)) * (1 + 0.07 * np.sin(10 * tall + 1.6 * np.cos(angle)))
        wide, high, deep = KNOT_SIZE
        place = np.stack([wide * ring * np.cos(angle), high * tall * np.ones_like(ring), deep * ring * np.sin(angle)], -1)
        place = (place + (KNOT[0], KNOT[1], KNOT_DEPTH)).astype(np.float32)
        cloud = Cloud()
        cloud.add(place, surface_normals(place), tone(KNOT_COLOR), ORGANZA_M, nook=1.6, thin=0.0)
        self._veil(cloud)

    def _sheet(self, rows, depth: float, bulge: float, is_loop: bool, rng: np.random.Generator) -> Cloud:
        u = np.linspace(0, 1, math.ceil((185 if is_loop else 470) * self.density) + 4, dtype=np.float32)
        v = np.linspace(-1, 1, math.ceil((140 if is_loop else 62) * self.density), dtype=np.float32)
        flat = patch(rows, u, v)
        u, w = u[:, None], v[None]
        twist = rng.uniform(0, TAU, 4)
        gather = np.exp(-u / 0.26)
        body = np.sin(3.14 * (0.04 + 0.96 * u)) ** 0.8
        if is_loop:
            height = bulge * body * (1 - 0.75 * w ** 2) + ORGANZA_FOLD * (0.5 + u) * np.sin(4.2 * w + twist[0] + 2.4 * u + 0.5 * math.sin(FLUTTER))
        else:
            height = bulge * np.sin(7.0 * u + twist[0] + 0.9 * w - FLUTTER) * smoothstep(0, 0.2, u)
            height = height + ORGANZA_FOLD * np.sin(3.6 * w + twist[1] + 6.0 * u - 2 * FLUTTER) * smoothstep(0.02, 0.2, u)
        height = height + 2.8 * gather * np.sin(12 * w + twist[2]) + 1.1 * np.sin(7.5 * w - 5.0 * u + twist[3] + FLUTTER) * body
        place = np.concatenate([flat, (depth + height).astype(np.float32)[..., None]], -1)
        half = np.linalg.norm(flat[:, -1:] - flat[:, :1], axis=-1) / 2
        hem = np.exp(-((1 - np.abs(w)) * half / 2.0) ** 2)
        hem = np.maximum(hem, np.exp(-((1 - u) * (170 if is_loop else 400) / 2.2) ** 2))
        cloud = Cloud()
        cloud.add(place, surface_normals(place), tone(ORGANZA_COLOR) * (1 - 0.25 * gather * np.sin(12 * w) ** 2)[..., None],
                  ORGANZA_M, glow=u, nook=gather, thin=hem)
        return cloud

    def _veil(self, cloud: Cloud) -> None:
        pixel, traits, _ = cloud.flatten(self)
        normal, u, hem = traits[:, NORMAL], traits[:, GLOW], traits[:, THIN]
        x = (pixel % self.width - self.shift[0]) / self.k
        warm = smoothstep(230, 440, x)
        alpha = 1 - (1 - ORGANZA_ALPHA) ** (1 / np.clip(normal[:, 2], 0.22, 1))
        alpha = np.maximum(np.maximum(alpha, HEM_ALPHA * hem), 0.62 * traits[:, NOOK])
        face = np.clip(0.40 + 0.60 * normal @ self.light, 0, 1)
        gold = np.clip(normal @ unit(self.light + np.array([0, 0, 1], np.float32)), 0, 1)
        cool = np.clip(normal @ unit(unit(FILL_DIRECTION) + np.array([0, 0, 1], np.float32)), 0, 1)
        run = np.exp(-((u - RUN_AT) / RUN_WIDTH) ** 2)
        shine = ORGANZA_SHINE * (0.55 + 0.65 * warm) * (gold ** 60 + 0.10 * gold ** 10) + RUN_LIGHT * run * (0.10 + 0.50 * gold ** 8)
        color = traits[:, ALBEDO] * (0.55 + 0.95 * face ** 2 * (0.75 + 0.35 * warm) + 0.45 * hem)[:, None] * tone(KEY_COLOR)
        color = color * alpha[:, None] + shine[:, None] * tone(KEY_COLOR)
        color += (ORGANZA_COOL * (1.1 - warm) * (cool ** 30 + 0.25 * cool ** 6))[:, None] * tone(FILL_COLOR)
        self.image[pixel] = self.image[pixel] * (1 - alpha[:, None]) + color
        self.kind[pixel] = ORGANZA_M

    def _butterflies(self) -> int:
        aloft = 0
        for index in np.argsort([butterfly[0][2] for butterfly in BUTTERFLIES]):
            place, size, head, up, tint, spread, flying = BUTTERFLIES[index]
            place = np.array(place, np.float64)
            if flying:
                aloft += 1
                self._trail()
            else:
                place = place + np.append(self._bend_at(place), 0)
            light = WING_LIGHT * (1.15 if flying else 1.0)
            self._butterfly(self.large[index], place, unit(head), unit(up), spread, 1.0, light, tint, place[2] > 0, size)
        return aloft

    def _butterfly(self, wings: Wings, place, head, up, spread: float, fade: float, light: float, tint: float, front: bool, size: float) -> None:
        up = unit(up - head * float(np.dot(up, head)))
        side = np.cross(head, up)
        pair = []
        for hand in (-1, 1):
            out = math.cos(spread) * up + hand * math.sin(spread) * side
            pair.append((float(out[2]), out, hand * math.cos(spread) * side - math.sin(spread) * up))
        pair.sort(key=lambda item: item[0])
        for number, (_, out, normal) in enumerate(pair):
            facing = abs(float(np.dot(normal, self.light)))
            outer = mix(tone(WING_COOL), tone(WING_WARM), min(1.0, max(0.0, tint + 0.35 * (facing - 0.5))))
            for flat, bright, alpha, share in wings.parts:
                spot = place + size * (flat[:, :1] * out + flat[:, 1:] * head + 0.10 * flat[:, :1] ** 2 * normal)
                color = tone(WING_HEART) + (outer - tone(WING_HEART)) * share
                power = light * (0.70 + 0.55 * facing) * (0.80 + 0.20 * number)
                self._blend(spot, color * bright * power, alpha * fade, WING_M, front)
        if size > max(SWARM_SIZE):
            self._insect(place, head, up, side, size, front)
    def _insect(self, place, head, up, side, size: float, front: bool) -> None:
        t = np.linspace(-0.42, 0.20, math.ceil(0.9 * size * self.density), dtype=np.float32)[:, None]
        v = np.linspace(-1, 1, 12, dtype=np.float32)
        girth = size * np.interp(t, (-0.42, -0.30, -0.10, -0.02, 0.08, 0.14, 0.20), (0.004, 0.020, 0.024, 0.030, 0.036, 0.026, 0.010))
        across = unit(np.cross(head, (0, 0, 1)))
        spot = place + (t * size)[..., None] * head + (girth * v)[..., None] * across
        shade = (0.55 + 0.75 * np.sqrt(1 - v ** 2) + 0.35 * np.sin(46 * t)).reshape(-1, 1)
        self._blend(spot.reshape(-1, 3), tone(BODY_COLOR) * shade, np.ones_like(shade), WING_M, front)
        s = np.linspace(0, 1, math.ceil(0.8 * size * self.density), dtype=np.float32)[:, None]
        for hand in (-1, 1):
            line = place + size * ((0.18 + 0.34 * s) * head + hand * 0.16 * s ** 1.3 * (side + 0.4 * across) - 0.10 * s ** 2 * up)
            self._blend(line, tone(WING_HEART) * (0.5 + 0.6 * s ** 8), 0.75 * np.ones_like(s), WING_M, front)

    def _blend(self, spot: np.ndarray, color: np.ndarray, alpha: np.ndarray, kind: int, front: bool) -> None:
        pixel = np.floor(spot[:, :2] * self.k + self.shift).astype(np.int64)
        keep = np.flatnonzero((pixel >= 0).all(axis=1) & (pixel[:, 0] < self.width) & (pixel[:, 1] < self.height))
        target = pixel[keep, 1] * self.width + pixel[keep, 0]
        if not front:
            free = np.isin(self.kind[target], (NONE_M, WING_M, DUST_M))
            keep, target = keep[free], target[free]
        color, alpha = color[keep], alpha[keep]
        self.image[target] = (self.image[target] * (1 - alpha) + color * alpha).astype(np.float32)
        self.kind[target] = kind

    def _trail(self) -> None:
        path = spline(TRAIL, np.linspace(0, 1, TRAIL_DOTS))
        for number, (x, y, z, light) in enumerate(path):
            share = number / TRAIL_DOTS
            seed = self.specks[number]
            spot = np.array([x, y]) + (9 + 16 * share) * seed[:2] + (0, 46 * share ** 1.5)
            self._dot(spot, 1.2 + 0.5 * abs(seed[2]), TRAIL_LIGHT * (1 - share) ** 1.4 * light, tone(DUST_COLOR), z > 0)

    def _release(self) -> int:
        for number, (x, y, size, spread, fade, lean, hand) in enumerate(FREED):
            spot = np.array([x, y, 0.0])
            head = unit((lean, -0.9, 0.2))
            up = unit((0.7 * hand, -0.35, 0.7))
            self._butterfly(self.little, spot, head, up, spread, fade, SWARM_LIGHT, 0.8, True, size)
            for step in range(6):
                seed = self.specks[(11 * number + step) % SPECKS]
                self._dot(spot[:2] + (9 * seed[0], 12 + 11 * step + 5 * seed[1]), 1.3, fade * (1 - step / 6), tone(DUST_COLOR), True)
        return len(FREED)

    def _sky(self) -> None:
        for i in np.flatnonzero(self.star_light > 0.04):
            self._dot(self.star_place[i], self.star_size[i], float(self.star_light[i]), self.star_color[i], False)
        for i in np.flatnonzero(self.dust_light > 0.06):
            self._dot(self.dust_place[i], 1.3, float(self.dust_light[i]), tone(DUST_COLOR), True)

    def _drift(self) -> None:
        spin = turning(np.array([angles for _, angles, _ in DRIFTERS]))
        for i, ((x, y), _, _) in enumerate(DRIFTERS):
            place = self.drift_shape[i] @ spin[i]
            light = 0.25 + np.abs(surface_normals(place) @ self.light)
            spot = (place + np.array([x, y, 0], np.float32)).reshape(-1, 3)
            color = light.reshape(-1, 1) * tone(PETAL_COLORS[PEACH][1]) * DRIFT_LIGHT
            self._blend(spot, color, np.ones((len(spot), 1), np.float32), PETAL_M, False)
    def _swing(self, image: np.ndarray, kind: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        rows, cols = np.flatnonzero(kind.any(axis=1)), np.flatnonzero(kind.any(axis=0))
        rows, cols = np.flatnonzero(kind.any(axis=1)), np.flatnonzero(kind.any(axis=0))
        if not len(rows):
            return image, kind
        slack = math.ceil(1.5 * TAIL_SWAY * self.k) + 1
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

    def _dot(self, place, size: float, light: float, color: np.ndarray, front: bool) -> None:
        x, y = np.asarray(place[:2]) * self.k + self.shift
        size = max(0.75, size * self.k)
        spot = self._spot(x, y, math.ceil(2.5 * size))
        if not spot:
            return
        dx, dy, target = spot
        glow = (light * np.exp(-(dx ** 2 + dy ** 2) / size ** 2)).ravel().astype(np.float32)
        if not front:
            free = np.isin(self.kind[target], (NONE_M, DUST_M))
            target, glow = target[free], glow[free]
        self.image[target] += glow[:, None] * color
        self.kind[target[glow > 0.25]] = DUST_M

    def _bend_at(self, place) -> np.ndarray:
        col, row = ((np.asarray(place[:2]) * self.k + self.shift) / self.sway_shrink).astype(np.int64)
        return self.bend[np.clip(row, 0, self.bend.shape[0] - 1), np.clip(col, 0, self.bend.shape[1] - 1)] / self.k

    def _sparkle(self) -> None:
        for i in np.flatnonzero(self.sparkle_light > 0.03):
            place = (self.sparkle_place[i] + self._bend_at(self.sparkle_place[i])) * self.k + self.shift
            self._star(*place, self.sparkle_reach[i], float(self.sparkle_light[i]), tone(SPARKLE_COLOR))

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
            surface = pygame.surfarray.make_surface((np.clip(image, 0, 1) * 255).astype(np.uint8).transpose(1, 0, 2))
            surface = pygame.transform.smoothscale(surface, self.sample)
            image = pygame.surfarray.array3d(surface).transpose(1, 0, 2).astype(np.float32) / 255.0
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
        around = box_blur(box_blur(level, 1, 0), 1, 1)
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
        return color + (shown - color) * 0.60 * smoothstep(0.85, 2.2, peak)

    def _layer(self, color: np.ndarray) -> pygame.Surface:
        pixels = (np.clip(color, 0, 1) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2)
        return pygame.transform.scale(pygame.surfarray.make_surface(pixels), self.grid_size).convert(self.canvas)

    def draw(self) -> pygame.Surface:
        image, kind, aloft = self.scene.render()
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
        self._draw_hud(aloft, int((char != self.blank).sum()))
        return self.canvas

    def _draw_hud(self, aloft: int, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),
                 (f"bloom 100%   butterflies aloft {aloft}", HUD_DIM),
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
