from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (0, 0, 0)
SEED = 7
VIEW_WIDTH = 1.0

FRAME_WIDTH = 740.0
CAMERA_CENTER = (460.0, 415.0)

OUTLINE = (
    ((400, 684), (352, 612), (292, 545), (232, 480), (178, 408), (142, 330), (136, 250), (166, 176), (228, 122), (304, 98), (378, 108), (434, 152), (462, 220), (472, 300)),
    ((436, 676), (462, 618), (530, 554), (612, 492), (690, 424), (748, 345), (768, 262), (746, 188), (690, 142), (618, 130), (548, 152), (500, 198), (478, 250), (472, 300)),
)
OUTLINE_WIDTH, OUTLINE_LIGHT = 24, 0.95
FILL_LIGHT = 0.20

# her çizgi: (noktalar, genişlik, ışık, parlak bant: (çizgi üzerindeki yeri, genişliği) ya da None)
STROKES = (
    (((420, 690), (375, 680), (343, 630), (358, 588), (405, 552), (475, 525), (555, 500), (630, 462), (680, 415), (694, 365)), 26, 1.00, (1.06, 0.16)),
    (((510, 520), (570, 506), (630, 476), (674, 428), (694, 370)), 46, 1.15, (0.93, 0.27)),
    (((690, 385), (650, 375), (588, 392), (540, 432), (522, 478), (540, 508), (590, 500), (650, 460)), 9, 0.80, (0.51, 0.23)),
    (((350, 560), (370, 505), (430, 470), (520, 445), (610, 410), (700, 392), (778, 345)), 26, 0.55, (0.91, 0.15)),
    (((606, 342), (600, 368), (650, 382), (710, 362), (760, 310), (780, 260), (765, 225), (735, 220)), 40, 0.85, (0.16, 0.23)),
    (((640, 375), (700, 345), (728, 285), (715, 215), (670, 182), (620, 183), (570, 215), (550, 255), (565, 285), (585, 290)), 24, 1.00, (0.01, 0.16)),
    (((700, 350), (695, 290), (680, 230), (640, 190), (580, 185), (510, 200), (470, 235), (455, 270)), 32, 0.70, (-0.04, 0.16)),
    (((745, 250), (720, 185), (670, 140), (610, 132), (550, 155), (500, 200), (478, 250), (490, 305), (520, 335)), 28, 0.50, (-0.13, 0.15)),
    (((658, 262), (630, 305), (590, 328), (558, 328)), 22, 0.55, None),
    (((352, 560), (340, 490), (310, 420), (255, 365), (195, 330), (152, 285), (160, 240), (200, 205), (250, 175)), 46, 1.10, (1.01, 0.16)),
    (((350, 600), (300, 540), (255, 480), (240, 430), (180, 390), (145, 320), (145, 265), (175, 220), (235, 185)), 22, 0.80, (1.06, 0.16)),
    (((320, 480), (270, 430), (200, 395), (155, 340), (145, 280)), 14, 1.00, (1.29, 0.29)),
    (((345, 590), (290, 545), (262, 500), (245, 440)), 26, 0.45, None),
    (((450, 262), (435, 205), (400, 155), (350, 128), (300, 130), (265, 165), (258, 205), (280, 242), (318, 258), (348, 245), (350, 222), (333, 203), (314, 210), (318, 232), (335, 232)), 36, 1.00, (-0.17, 0.14)),
    (((290, 215), (305, 185), (335, 178), (358, 190), (362, 205)), 13, 1.30, None),
    (((180, 192), (215, 160), (280, 125), (340, 92), (400, 78), (445, 100), (466, 145), (468, 200), (455, 255), (465, 310), (478, 340)), 30, 0.62, (0.17, 0.13)),
    (((375, 98), (418, 108), (440, 145), (450, 200), (452, 250), (455, 300)), 44, 0.85, (-0.42, 0.23)),
    (((240, 180), (300, 140), (370, 130), (420, 160), (445, 230)), 22, 0.60, (0.08, 0.21)),
    (((456, 250), (454, 305), (432, 345), (402, 356), (384, 332), (388, 300), (410, 283), (428, 290)), 14, 0.95, None),
    (((380, 255), (420, 262), (455, 262)), 24, 0.35, None),
    (((470, 562), (445, 583), (412, 575)), 11, 0.70, (2.02, 0.40)),
    (((400, 688), (436, 680), (450, 645), (438, 608), (412, 594), (392, 608), (394, 632), (412, 638), (420, 622)), 15, 1.15, (1.32, 0.20)),
    (((392, 672), (362, 620), (372, 565), (415, 520)), 32, 0.60, None),
    (OUTLINE[0], OUTLINE_WIDTH, OUTLINE_LIGHT, (0.58, 0.08)),
    (OUTLINE[1], OUTLINE_WIDTH, OUTLINE_LIGHT, (0.58, 0.08)),
)
RIBBON_LIGHT, RIBBON_WIDTH, HAIR_LIGHT = 1.10, 1.28, 1.0
HAIRS, HAIR_SPREAD = 8, 1.20
TWIST, TWIST_SLIM = 0.95, 0.42
WAVER, RIBBON_SWAY = 3.2, 4.57  # kurdele kıvrımlarının duruş açısı (radyan)
FLOW_WAVES, FLOW_SHIFT, FLOW_SHARE = 1.4, 1.14, 0.75  # parlak dalgaların kurdele üzerindeki yeri (radyan)
SHEEN_LIGHT = 1.1

FIBERS, FIBER_SPREAD, FIBER_LIGHT = 54, 120, 0.50
FIBER_ROOT = (420.0, 1080.0)
FIBER_SHINE, FIBER_BEND = 0.571, 1.714  # ışık tellerindeki parlak bölge ve eğilme yönü (radyan)

SHARDS, SHARD_SIZE, SHARD_LIGHT = 38, (5.0, 11.0), 1.0
SPARKLES, SPARKLE_LIGHT, SPARKLE_SIZE = 64, 2.2, (9.0, 25.0)
SPARKLE_WIDTH = 1.15

SMOKE_SWIRL = 4.57  # duman kıvrımlarının duruş açısı (radyan)
SMOKE_LIGHT, SMOKE_LINES, SMOKE_SHARPNESS = 1.05, (3, 7), 5
SMOKE_VEIL, SMOKE_EDGE, SMOKE_WISP, SMOKE_HAZE = 0.48, 0.34, 0.50, 0.06
SMOKE_COVER, SMOKE_REACH = (0.18, 0.62), 0.115
HALO_LIGHT = 0.55

LIGHT_STEPS = (0.0, 0.20, 0.55, 1.05, 1.80, 3.00)
LIGHT_COLORS = ((0, 0, 0), (104, 10, 52), (214, 28, 116), (250, 92, 172), (255, 178, 222), (255, 240, 250))
SMOKE_ROSE, SMOKE_WINE, SMOKE_CREST = (206, 74, 136), (150, 34, 70), (255, 176, 214)
HALO_COLOR, SPARKLE_COLOR = (150, 22, 70), (255, 240, 250)

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.50
BRIGHTNESS = 1.20
SHARPNESS = 0.70
GLOW_TINT = 0.22
EDGE_CONTRAST, EDGE_SHARE = 0.09, 0.32
EDGE_FILL = 0.35
EDGE_LIGHT = 1.10
DARKEST_LETTER = 0.030
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"
HUD_SIZE, HUD_MARGIN = 26, 56
USERNAME = "diamondart.dev"
HUD_COLOR = (225, 225, 230)
HUD_DIM = (140, 104, 122)

GLOW_LIGHT = 0.85
BLOOM_SCALE = 4
BLOOM_RADII = (2, 7, 20)
BLOOM_GAINS = (0.22, 0.20, 0.20)
BLOOM_THRESHOLD = 0.34
BLOOM_CEILING = 1.1
BLOOM_TINT = (0.92, 0.50, 1.0)

NONE_M, SMOKE_M, FIBER_M, RIBBON_M, SPARK_M = range(5)
WORDS = {
    SMOKE_M: "smoke",
    FIBER_M: "light",
    RIBBON_M: "love",
    SPARK_M: "*+\u00b7",
}
EDGE_CHARS = "/\\|_-=()[]<>^v~'`\",.:;+*LJTYV7rjilcoxzbdpq"
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
TAU = 2 * math.pi


def tone(color) -> np.ndarray:
    return np.array(color, np.float32) / 255.0


def smoothstep(low, high, value):
    t = np.clip((value - low) / (high - low), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mix(first, second, amount) -> np.ndarray:
    amount = np.asarray(amount, np.float32)
    return first + (second - first) * amount[..., None]


def spline(points, t: np.ndarray) -> np.ndarray:
    points = np.asarray(points, np.float32)
    padded = np.concatenate([2 * points[:1] - points[1:2], points, 2 * points[-1:] - points[-2:-1]])
    place = np.clip(t, 0.0, 1.0) * (len(points) - 1)
    index = np.minimum(place.astype(np.int64), len(points) - 2)
    f = (place - index).astype(np.float32)[..., None]
    a, b, c, d = (padded[index + k] for k in range(4))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def even_path(points, step: float) -> np.ndarray:
    fine = spline(points, np.linspace(0, 1, 600))
    for _ in range(12):
        fine[1:-1] = 0.25 * fine[:-2] + 0.5 * fine[1:-1] + 0.25 * fine[2:]
    length = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(fine, axis=0).T))])
    place = np.linspace(0, length[-1], max(8, math.ceil(length[-1] / step)))
    return np.stack([np.interp(place, length, fine[:, 0]), np.interp(place, length, fine[:, 1])], -1).astype(np.float32)


def normals(path: np.ndarray) -> np.ndarray:
    along = np.gradient(path, axis=0)
    along = along / np.maximum(np.linalg.norm(along, axis=1, keepdims=True), 1e-6)
    return np.stack([-along[:, 1], along[:, 0]], -1)


def value_noise(x, y, seed: int) -> np.ndarray:
    table = np.random.default_rng(seed).random((64, 64)).astype(np.float32)
    column, row = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - column, y - row
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    corner = lambda i, j: table[(row + j) % 64, (column + i) % 64]
    return (corner(0, 0) * (1 - fx) + corner(1, 0) * fx) * (1 - fy) + (corner(0, 1) * (1 - fx) + corner(1, 1) * fx) * fy


def fbm(x, y, octaves: int, seed: int) -> np.ndarray:
    total = sum(value_noise(x * 2 ** i, y * 2 ** i, seed + i) * 0.5 ** i for i in range(octaves))
    return total / sum(0.5 ** i for i in range(octaves))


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


class Ribbons:
    def __init__(self, k: float):
        self.k, self.parts = k, []
        rng = np.random.default_rng(SEED)
        for points, width, light, sheen in STROKES:
            self._stroke(rng, points, width, light, sheen)
        (self.place, self.side, self.offset, self.weight, self.share, self.sheen, self.bend, self.twist, self.waver) = (
            np.concatenate(part).astype(np.float32) for part in zip(*self.parts))
        self.parts = []

    def _stroke(self, rng, points, width: float, light: float, sheen) -> None:
        step, width = 0.62 / self.k, width * RIBBON_WIDTH
        path = even_path(points, step)
        side, count = normals(path), len(path)
        u = np.linspace(0, 1, count, dtype=np.float32)
        profile = np.clip(np.sin(math.pi * u), 0, 1) ** 0.62
        twist, bend, lean = rng.uniform(0, TAU), rng.uniform(0, TAU), rng.choice((-1, 1))
        seed, grain = int(rng.integers(1000)), rng.uniform(0, 50)
        columns = max(3, math.ceil(width * self.k / 0.62))
        v = np.linspace(-1, 1, columns, dtype=np.float32)
        across, along = np.meshgrid(v, u)
        length = count * step
        streak = value_noise(across * width * 0.16 + grain, along * length / 90 + grain, seed)
        fine = value_noise(across * width * 0.50 + grain, along * length / 160, seed + 1)
        edge = np.exp(-((across * lean - 0.90) / 0.10) ** 2) + 0.45 * np.exp(-((across * lean + 0.93) / 0.08) ** 2)
        paint = 0.22 + 0.95 * streak ** 2 + 0.55 * smoothstep(0.55, 0.9, fine) + 1.10 * edge
        paint = paint * (0.30 + 0.70 * smoothstep(-1.1, 0.9, across * lean)) * smoothstep(0, 0.06, along) * smoothstep(1, 0.92, along)
        area = (step * self.k) * (width * self.k / columns)
        self._add(path, side, across * 0.5 * width * profile[:, None], RIBBON_LIGHT * light * paint * area, along, sheen, bend, twist + TWIST * TAU * along, 0.0)
        for number in range(HAIRS):
            spot = rng.uniform(-HAIR_SPREAD, HAIR_SPREAD)
            wander = 0.32 * np.sin(TAU * rng.uniform(0.4, 1.3) * u + rng.uniform(0, TAU))
            begin, end = np.sort(rng.uniform(-0.15, 1.15, 2))
            begin, end = min(begin, 0.45), max(end, 0.60)
            fade = smoothstep(begin, begin + 0.15, u) * smoothstep(end, end - 0.15, u)
            hair = (0.5 * width + 5) * (spot + wander) * (0.25 + 0.75 * profile)
            strength = HAIR_LIGHT * light * rng.uniform(0.25, 1.0) ** 1.5 * fade * step * self.k
            self._add(path, side, hair[:, None], strength[:, None], u[:, None], sheen, bend + spot, twist + TWIST * TAU * u[:, None], rng.uniform(0.4, 1.0))

    def _add(self, path, side, offset, weight, share, sheen, bend, twist, waver) -> None:
        shape = np.broadcast_shapes(offset.shape, weight.shape)
        spread = lambda value: np.broadcast_to(value, shape).ravel()
        shine = 0.0 if sheen is None else SHEEN_LIGHT * np.exp(-((share - sheen[0]) / sheen[1]) ** 2)
        self.parts.append((np.repeat(path, shape[1], 0), np.repeat(side, shape[1], 0), spread(offset), spread(weight), spread(share),
                           spread(shine), spread(bend), spread(twist), spread(waver)))

    def light(self) -> tuple[np.ndarray, np.ndarray]:
        share, bend = self.share, self.bend
        slim = TWIST_SLIM + (1 - TWIST_SLIM) * np.abs(np.cos(0.5 * self.twist + 0.55 * np.sin(bend + RIBBON_SWAY)))
        waver = WAVER * (0.35 + self.waver) * np.sin(TAU * 1.1 * share + bend - RIBBON_SWAY)
        place = self.place + self.side * (self.offset * slim + waver)[:, None]
        flow = (0.5 + 0.5 * np.cos(TAU * FLOW_WAVES * share + bend - FLOW_SHIFT)) ** 3
        light = 1 - FLOW_SHARE * 0.5 + FLOW_SHARE * 1.3 * flow + self.sheen
        return place, self.weight * light


class Fibers:
    def __init__(self, k: float):
        rng, parts = np.random.default_rng((SEED, 2)), []
        ends = np.concatenate([even_path(STROKES[i][0], 9.0)[:14] for i in (0, 9, 10, 22)])
        ends = ends[rng.integers(0, len(ends), FIBERS)]
        ends = ends[np.argsort(ends[:, 0])]
        for number, end in enumerate(ends):
            lean = 2 * (number + 0.5) / FIBERS - 1
            root = np.array(FIBER_ROOT) + (FIBER_SPREAD * lean, rng.uniform(0, 40))
            waist = ends.mean(0) + (30 * lean, 0)
            path = even_path((root, root + 0.36 * (waist - root) + (30 * lean + rng.normal(0, 7), 0), root + 0.70 * (waist - root) + (rng.normal(0, 6), 0), end + 0.12 * (root - end) * (0.3, 1), end), 0.7 / k)
            u = np.linspace(0, 1, len(path))
            rng.random(2)  # kullanılmayan iki çekiliş: tellerin biçimi bu rastgele sıraya bağlı
            strength = FIBER_LIGHT * rng.uniform(0.2, 1.0) ** 1.5 * 0.315 * smoothstep(0.0, 0.35, u)
            parts.append((path, strength, u, np.full(len(u), rng.random())))
        self.place, self.weight, self.share, self.bend = (np.concatenate(part).astype(np.float32) for part in zip(*parts))

    def light(self) -> tuple[np.ndarray, np.ndarray]:
        share, bend = self.share, self.bend
        rise = (0.5 + 0.5 * np.cos(TAU * (1.5 * share + bend) + FIBER_SHINE)) ** 6
        sway = 5.0 * np.sin(TAU * (share + bend) + FIBER_BEND) * share * (1 - share) * 4
        return self.place + np.stack([sway, 0 * sway], -1), self.weight * (0.55 + 1.5 * rise)


def smoke_light(x: np.ndarray, y: np.ndarray, aura: np.ndarray, fill: np.ndarray) -> np.ndarray:
    first, second = fbm(x * 1.6, y * 1.6, 4, 21), fbm(x * 1.6 + 5.2, y * 1.6 + 1.3, 4, 23)
    wide = fbm(x * 1.8 + 1.4 * first, y * 0.9 + 1.2 * second, 5, 25)
    thin = fbm(x * 2.4 + 1.6 * second, y * 0.8 - 0.8 * first, 4, 29)
    along, across = fbm(x * 2.0, y * 2.0, 3, 31) - 0.5, fbm(x * 2.0 + 3.3, y * 2.0, 3, 37) - 0.5
    gate_a, gate_b = fbm(x * 3.0 + 2.0 * second, y * 2.4, 3, 45), fbm(x * 3.6, y * 3.0 + 2.0 * first, 3, 47)
    cover = SMOKE_LIGHT * smoothstep(*SMOKE_COVER, fbm(x * 1.1 + 0.6 * first, y * 0.9, 4, 41)) * np.clip(aura, 0, 1) ** 0.7
    tint = mix(tone(SMOKE_WINE), tone(SMOKE_ROSE), smoothstep(0.35, 0.65, fbm(x * 2.0 + 9.0, y * 2.0, 3, 43)))
    halo = HALO_LIGHT * np.clip(aura, 0, 1)[..., None] * tone(HALO_COLOR)
    inner = FILL_LIGHT * fill[..., None] * tone(HALO_COLOR)
    c, s = math.cos(SMOKE_SWIRL), math.sin(SMOKE_SWIRL)
    first = TAU * SMOKE_LINES[0] * wide + 1.6 * (along * c + across * s) - SMOKE_SWIRL
    second = TAU * SMOKE_LINES[1] * thin + 1.2 * (across * c - along * s) - 2 * SMOKE_SWIRL
    gate_a = smoothstep(0.25, 0.95, 0.5 + 0.5 * np.cos(TAU * 2 * gate_a + SMOKE_SWIRL))
    gate_b = smoothstep(0.25, 0.95, 0.5 + 0.5 * np.cos(TAU * 2 * gate_b - SMOKE_SWIRL))
    wave = 0.5 + 0.5 * np.cos(first)
    veil = (0.5 + 0.5 * gate_a) * smoothstep(0.50, 0.95, wave)
    edge = (0.3 + 0.7 * gate_a) * np.exp(-((wave - 0.55) / 0.20) ** 2)
    wisp = (0.2 + 0.8 * veil) * gate_b * (0.5 + 0.5 * np.cos(second)) ** SMOKE_SHARPNESS
    strength = cover * (SMOKE_VEIL * veil + SMOKE_EDGE * edge + SMOKE_WISP * wisp + SMOKE_HAZE)
    color = mix(tint, tone(SMOKE_CREST), np.minimum(0.6 * (edge + wisp), 0.5))
    return (color * strength[..., None] + halo + inner).astype(np.float32)


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.ribbons, self.fibers = Ribbons(self.k), Fibers(self.k)
        rows, columns = math.ceil(height / CELL_SAMPLES[1]), math.ceil(width / CELL_SAMPLES[0])
        x = ((np.arange(columns) + 0.5) * CELL_SAMPLES[0] - width / 2) / width * VIEW_WIDTH + 0.5
        y = ((np.arange(rows) + 0.5) * CELL_SAMPLES[1] - height / 2) / width * VIEW_WIDTH + 0.89
        x, y = np.meshgrid(x.astype(np.float32), y.astype(np.float32))
        self.smoke = smoke_light(x, y, self._aura(x, y), self._fill(x, y))
        rng = np.random.default_rng((SEED, 5))
        path = np.concatenate([even_path(stroke[0], 6.0) for stroke in STROKES])
        pick = rng.integers(0, len(path), SPARKLES)
        self.sparkle_place = path[pick] + rng.normal(0, 1, (SPARKLES, 2)) * np.where(rng.random(SPARKLES) < 0.6, 7, 42)[:, None]
        self.sparkle_light = (0.5 + 0.5 * np.cos(TAU * rng.random(SPARKLES))) ** 7
        self.sparkle_size = rng.uniform(*SPARKLE_SIZE, SPARKLES)
        pick = rng.integers(0, len(path), SHARDS)
        self.shard_place = path[pick] + rng.normal(0, 34, (SHARDS, 2))
        self.shard_angle, self.shard_size = rng.uniform(0, TAU, SHARDS), rng.uniform(*SHARD_SIZE, SHARDS)
        self.shard_place += np.stack([9 * np.sin(self.shard_angle), 12 * np.cos(self.shard_angle)], -1)
        grain = np.linspace(0, 1, math.ceil(2.6 * SHARD_SIZE[1] * self.k) + 2)
        a, b = (part.ravel() for part in np.meshgrid(grain, grain))
        inside = a + b <= 1
        self.shard_grain = np.stack([a[inside] - 1 / 3, b[inside] - 1 / 3], -1)

    def _aura(self, x: np.ndarray, y: np.ndarray) -> np.ndarray:
        place = np.concatenate([even_path(stroke[0], 4.0) for stroke in STROKES])
        place = (place - CAMERA_CENTER) / FRAME_WIDTH + (0.5, 0.89)
        aura = np.zeros(x.shape, np.float32)
        for spot in place[::3]:
            aura += np.exp(-((x - spot[0]) ** 2 + (y - spot[1]) ** 2) / (2 * SMOKE_REACH ** 2))
        return aura / np.quantile(aura, 0.97)

    def _fill(self, x: np.ndarray, y: np.ndarray) -> np.ndarray:
        border = np.concatenate([even_path(OUTLINE[0], 8.0), even_path(OUTLINE[1], 8.0)[::-1]])
        border = (border - CAMERA_CENTER) / FRAME_WIDTH + (0.5, 0.89)
        inside = np.zeros(x.shape, bool)
        for (ax, ay), (bx, by) in zip(border, np.roll(border, -1, 0)):
            if ay != by:
                inside ^= ((ay > y) != (by > y)) & (x < ax + (bx - ax) * (y - ay) / (by - ay))
        return soft_blur(inside.astype(np.float32), max(1, round(0.008 / (x[0, 1] - x[0, 0]))))

    def project(self, place: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return ((place[:, 0] - CAMERA_CENTER[0]) * self.k + self.width / 2, (place[:, 1] - CAMERA_CENTER[1]) * self.k + self.height / 2)

    def _gather(self, place: np.ndarray, weight: np.ndarray) -> np.ndarray:
        x, y = self.project(place)
        x, y = x - 0.5, y - 0.5
        column, row = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
        fx, fy = x - column, y - row
        total = np.zeros(self.width * self.height, np.float64)
        for right, down in ((0, 0), (1, 0), (0, 1), (1, 1)):
            col, line = column + right, row + down
            inside = (col >= 0) & (col < self.width) & (line >= 0) & (line < self.height)
            part = weight * (fx if right else 1 - fx) * (fy if down else 1 - fy)
            total += np.bincount((line * self.width + col)[inside], part[inside], self.width * self.height)
        return total.astype(np.float32)

    def render(self) -> tuple[np.ndarray, np.ndarray, float]:
        smoke = np.repeat(np.repeat(self.smoke, CELL_SAMPLES[1], 0)[:self.height], CELL_SAMPLES[0], 1)[:, :self.width]
        ribbon = self._gather(*self.ribbons.light())
        fiber = self._gather(*self.fibers.light())
        ribbon = ribbon + self._shards()
        light = ribbon + fiber
        color = np.stack([np.interp(light, LIGHT_STEPS, [tone(step)[i] for step in LIGHT_COLORS]) for i in range(3)], -1).astype(np.float32)
        self.image = smoke.reshape(-1, 3) * np.clip(1 - 0.8 * light, 0, 1)[:, None] + color
        self.kind = np.where(ribbon > 0.10, RIBBON_M, np.where(fiber > 0.06, FIBER_M, SMOKE_M)).astype(np.uint8)
        self._sparkle()
        shown = ribbon[ribbon > 0.10]
        glow = float(np.clip(shown.mean() / 1.15, 0, 1)) if len(shown) else 0.0
        return self.image.reshape(self.height, self.width, 3), self.kind.reshape(self.height, self.width), glow

    def _shards(self) -> np.ndarray:
        size, angle = self.shard_size, self.shard_angle
        c, s = np.cos(angle)[:, None], np.sin(angle)[:, None]
        a, b = self.shard_grain[:, 0], self.shard_grain[:, 1]
        x = self.shard_place[:, 0, None] + size[:, None] * 1.6 * (c * a - s * b)
        y = self.shard_place[:, 1, None] + size[:, None] * 1.6 * (s * a + c * b)
        area = 0.5 * (1.6 * size * self.k) ** 2 / len(a)
        light = SHARD_LIGHT * (0.55 + 0.75 * (0.5 + 0.5 * np.sin(2 * angle)) ** 2) * area
        return self._gather(np.stack([x.ravel(), y.ravel()], -1), np.repeat(light, len(a)))

    def _star(self, x: float, y: float, size: float, light: float, color: np.ndarray) -> None:
        arm = size * self.k
        reach = math.ceil(1.5 * arm)
        left, right = max(0, int(x) - reach), min(self.width, int(x) + reach + 1)
        top, bottom = max(0, int(y) - reach), min(self.height, int(y) + reach + 1)
        if left >= right or top >= bottom or light < 0.03:
            return
        dx = np.abs(np.arange(left, right) + 0.5 - x)[None]
        dy = np.abs(np.arange(top, bottom) + 0.5 - y)[:, None]
        thin = max(0.6, SPARKLE_WIDTH * self.k)
        star = np.exp(-(dy / thin) ** 2 - (dx / (0.55 * arm)) ** 2) + np.exp(-(dx / thin) ** 2 - (dy / (0.55 * arm)) ** 2)
        star = (light * (star + 0.9 * np.exp(-(dx ** 2 + dy ** 2) / (2.8 * self.k) ** 2))).ravel().astype(np.float32)
        target = (np.arange(top, bottom)[:, None] * self.width + np.arange(left, right)).ravel()
        self.image[target] += star[:, None] * color
        self.kind[target[star > 0.35]] = SPARK_M

    def _sparkle(self) -> None:
        x, y = self.project(self.sparkle_place)
        for i in np.flatnonzero(self.sparkle_light > 0.03):
            pulse = float(self.sparkle_light[i])
            self._star(x[i], y[i], self.sparkle_size[i] * (0.45 + 0.55 * pulse), SPARKLE_LIGHT * pulse, tone(SPARKLE_COLOR))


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

    def _bloom(self, image: np.ndarray, strength: float) -> np.ndarray:
        rows, cols = self.small
        padded = np.zeros((rows * self.shrink, cols * self.shrink, 3), np.float32)
        padded[:image.shape[0], :image.shape[1]] = np.minimum(image, BLOOM_CEILING)
        small = padded.reshape(rows, self.shrink, cols, self.shrink, 3).mean(axis=(1, 3))
        peak = small.max(axis=2, keepdims=True)
        bright = small * np.clip((peak - BLOOM_THRESHOLD) / (1 - BLOOM_THRESHOLD), 0, 1)
        glow = sum(gain * soft_blur(bright, max(1, round(radius * self.scene.width / WIDTH * BLOOM_SCALE / self.shrink))) for radius, gain in zip(BLOOM_RADII, BLOOM_GAINS))
        glow = np.maximum(glow * np.array(BLOOM_TINT, np.float32) * strength - 0.003, 0)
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
        color = color * BRIGHTNESS
        peak = np.maximum(color.max(axis=-1, keepdims=True), 1e-6)
        shown = np.where(peak > 0.75, 1 - 0.25 * np.exp(-(np.maximum(peak, 0.75) - 0.75) / 0.25), peak)
        soft = np.where(color > 0.75, 1 - 0.25 * np.exp(-(np.maximum(color, 0.75) - 0.75) / 0.25), color)
        return 0.5 * (color * (shown / peak) + soft)

    def _layer(self, color: np.ndarray) -> pygame.Surface:
        pixels = (np.clip(color, 0, 1) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2)
        return pygame.transform.scale(pygame.surfarray.make_surface(pixels), self.grid_size).convert(self.canvas)

    def draw(self) -> pygame.Surface:
        image, kind, glow_share = self.scene.render()
        glow = self._bloom(image, GLOW_LIGHT)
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
        self._draw_hud(glow_share, int((char != self.blank).sum()))
        return self.canvas

    def _draw_hud(self, glow: float, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),
                 (f"heart 100%   glow {glow:4.0%}", HUD_DIM),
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
