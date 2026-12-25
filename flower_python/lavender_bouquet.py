from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (0, 0, 0)
SEED = 17
VIEW_WIDTH = 1.0

FRAME_WIDTH = 720.0
CAMERA_CENTER = (360.0, 712.0)
DENSITY = 1.35

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.70
BRIGHTNESS = 1.25
VIVID = 1.08
SHARPNESS = 0.80
GLOW_TINT = 0.28
EDGE_CONTRAST, EDGE_SHARE = 0.07, 0.26
EDGE_FILL = 0.35
EDGE_LIGHT = 1.12
DARKEST_LETTER = 0.030
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"
HUD_SIZE, HUD_MARGIN = 26, 56
USERNAME = "diamondart.dev"
HUD_COLOR = (225, 225, 230)
HUD_DIM = (120, 112, 150)

KNOT = (356.0, 930.0, 0.0)
SPIKES = 84
SPIKE_SPREAD, SPIKE_FLARE, SPIKE_UPRIGHT = 0.95, 0.95, 0.40
SPIKE_OUT = (235.0, 0.42)
SPIKE_LENGTH = (0.62, 1.06)
SPIKE_DEPTH = 0.65
SPIKE_ARCH = 10.0
RIM_PASS, STEM_ROOM = 1.02, 0.78
HEAD_SHARE = 0.88
WHORL_GAP, WHORL_SPACING = 12.0, 1.30
WHORL_FLORETS = 6
WHORL_RADIUS = (7.2, 3.0)
WHORL_LIFT = 0.45
FLORET_SIZE = (3.9, 2.4)
STEM_RADIUS = 1.4
FOOT_DROP, FOOT_SPREAD = (172.0, 204.0), 0.10

CONE_HEIGHT, CONE_TILT = 315.0, 0.30
CONE_RADIUS = (22.0, 262.0)
CONE_FLARE = 0.85
CONE_SKEW = (0.14, 0.4)
RIM_CORNERS, RIM_DEPTH = 6, 0.30
SKIRT, SKIRT_FLARE, SKIRT_CUT = 0.27, 1.5, 0.60
CREASES, CREASE_DEPTH = 12, 0.09

TWINE_TURNS, TWINE_BAND, TWINE_RADIUS = 4, 14.0, 1.7
TWINE_KNOT = (10.0, 4.0, 5.0)
BOW_RINGS = (
    ((0, 0, 0), (-12, -14, 4), (-28, -12, 6), (-27, 2, 6), (-12, 5, 3), (0, 0, 0)),
    ((0, 0, 0), (10, -12, 4), (24, -10, 4), (24, 3, 3), (10, 4, 2), (0, 0, 0)),
)
TWINE_TAILS = (
    ((0, 0, 0), (4, 14, 2), (12, 30, 2), (18, 42, 2)),
    ((0, 0, 0), (22, 26, 0), (60, 78, -4), (120, 140, -8), (200, 186, -10), (262, 196, -12)),
)
TAG_SIZE, TAG_HOLE, TAG_CHAMFER = (42.0, 104.0), 9.0, 9.0
TAG_ANGLE, TAG_YAW = 0.38454, 0.18  # etiketin ipte asılı durduğu açı (radyan)

SWAY, SWAY_LAG = 7.0, 0.006
SWAY_BEND = 2.855993  # başakların rüzgârla eğildiği yön (radyan)
SWAY_FROM, SWAY_FULL, SWAY_DIP = 640.0, 330.0, 0.20
WAVE_SHIFT = 0.727273  # yıldız, koku ve parıltı dalgalarının dizideki yeri
SCENT = 120
SCENT_RISE, SCENT_DRIFT, SCENT_CURL = (130.0, 280.0), 30.0, (8.0, 22.0)
SCENT_SIZE, SCENT_LIGHT = (1.0, 2.5), 1.6
STARS, STAR_LIGHT = 150, 0.38
SMOKE_LIGHT, SMOKE_LINES, SMOKE_REACH = 0.55, (2, 6), 0.16
SMOKE_CLOUDS = (((360.0, 430.0), (250.0, 190.0), 1.0), ((356.0, 780.0), (170.0, 200.0), 0.6))
SMOKE_ANGLE = 4.569589  # sisin kıvrımlarının döndüğü açı (radyan)
HALO_LIGHT = 0.10
SPARKLES = 36
SPARKLE_REACH = (10.0, 26.0)
SPARKLE_WIDTH = 1.0
SPARKLE_RATE = (3, 7)
SPARKLE_LIGHT = 2.6
SPARKLE_SHARPNESS = 7.0

LIGHT = (-0.42, -0.66, 0.62)
KEY_LIGHT, DIFFUSE_WRAP = 1.45, 0.25
KEY_COLOR = (222, 214, 255)
AMBIENT, AMBIENT_COLOR = 0.26, (120, 110, 210)
RIM_LIGHT, RIM_POWER, RIM_COLOR = 0.85, 2.2, (150, 130, 255)
NOOK_RADIUS, NOOK_DEPTH, NOOK_DARK = 7.0, 40.0, 0.72
NOOK_FLOOR = -260.0

FLORET_DEEP, FLORET_BODY, FLORET_LILAC = (64, 42, 168), (124, 88, 232), (206, 162, 255)
FLORET_GLOW, FLORET_LIP = 0.10, 0.30
STEM_COLOR, FOOT_COLOR, STEM_HEAD = (82, 106, 104), (64, 82, 108), (100, 88, 150)
STEM_INSIDE = 0.50
FILM_COLOR, FILM_SHINE = (118, 116, 255), (222, 222, 255)
FILM_ALPHA, FILM_EDGE_ALPHA, FILM_SPEC_ALPHA, FILM_OPAQUE = 0.28, 0.35, 0.40, 0.85
FILM_AMBIENT, FILM_DIFFUSE, FILM_SHEEN = 0.20, 0.28, 0.30
FILM_SPEC, FILM_SHARP, FILM_EDGE = 1.10, 22.0, 0.55
TWINE_COLOR, TAG_COLOR = (118, 120, 236), (170, 174, 236)
GLOW_COLOR = (196, 146, 255)
SCENT_COLOR = (206, 176, 255)
SMOKE_VIOLET, SMOKE_BLUE, HALO_COLOR = (104, 72, 186), (66, 78, 152), (84, 58, 170)
STAR_COLOR = (190, 196, 255)
SPARKLE_COLOR = (244, 238, 255)

LIGHT_RANGE = 3.0
BLOOM_SCALE = 4
BLOOM_RADII = (2, 6, 18)
BLOOM_GAINS = (0.20, 0.20, 0.18)
BLOOM_THRESHOLD = 0.40
BLOOM_CEILING = 1.0
BLOOM_TINT = (0.80, 0.66, 1.0)

NONE_M, SMOKE_M, STAR_M, STEM_M, FLORET_M, WRAP_M, TWINE_M, TAG_M, SCENT_M, SPARK_M = range(10)
WORDS = {
    SMOKE_M: "mist",
    STAR_M: "\u00b7.",
    STEM_M: "stem",
    FLORET_M: "lavender",
    WRAP_M: "cellophane",
    TWINE_M: "twine",
    TAG_M: "bloomwithgrace",
    SCENT_M: "\u00b7*",
    SPARK_M: "*+\u00b7",
}
EDGE_CHARS = "/\\|_-=()[]<>^v~'`\",.:;+*LJTYV7rjilcoxzbdpq"
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
NORMAL, ALBEDO = slice(0, 3), slice(3, 6)
GLOSS, GLOW, DEPTH, NOOK = 6, 7, 8, 9
CHANNELS = 10
TAU = 2 * math.pi
GOLDEN = math.pi * (3 - math.sqrt(5))
SEGMENT = 120


def tone(color) -> np.ndarray:
    return np.array(color, np.float32) / 255.0


def smoothstep(low, high, value):
    t = np.clip((np.asarray(value, np.float32) - low) / (high - low), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mix(first, second, amount) -> np.ndarray:
    return first + (second - first) * np.asarray(amount, np.float32)[..., None]


def unit(vector) -> np.ndarray:
    vector = np.asarray(vector, np.float32)
    return vector / np.maximum(np.linalg.norm(vector, axis=-1, keepdims=True), 1e-6)


def triangle(value):
    return 1 - np.abs(2 * (value % 1.0) - 1)


def spline(points, t: np.ndarray) -> np.ndarray:
    points = np.asarray(points, np.float32)
    padded = np.concatenate([2 * points[:1] - points[1:2], points, 2 * points[-1:] - points[-2:-1]])
    place = np.clip(t, 0.0, 1.0) * (len(points) - 1)
    index = np.minimum(place.astype(np.int64), len(points) - 2)
    f = (place - index).astype(np.float32).reshape(-1, *[1] * (points.ndim - 1))
    a, b, c, d = (padded[index + k] for k in range(4))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def arc_resample(points, step: float):
    dense = spline(points, np.linspace(0, 1, SEGMENT * (len(points) - 1) + 1))
    length = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(dense, axis=0), axis=1))])
    s = np.linspace(0, length[-1], max(2, math.ceil(length[-1] / step) + 1))
    line = np.stack([np.interp(s, length, dense[:, i]) for i in range(3)], -1).astype(np.float32)
    return line, s, length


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


def surface_normals(place: np.ndarray) -> np.ndarray:
    down, across = np.gradient(place, axis=-3), np.gradient(place, axis=-2)
    normal = unit(np.cross(down, across))
    return normal * np.where(normal[..., 2:] < 0, -1, 1)


def tube(line: np.ndarray, radius: float, density: float) -> tuple[np.ndarray, np.ndarray]:
    v = np.linspace(-1, 1, max(4, math.ceil(2 * radius * density) + 2), dtype=np.float32)
    along = unit(np.gradient(line, axis=0))
    side = unit(np.cross(along, np.array([0, 0, 1], np.float32)))
    front = np.cross(side, along)
    front = front * np.where(front[:, 2:] < 0, -1, 1)
    normal = side[:, None] * v[None, :, None] + front[:, None] * np.sqrt(1 - v ** 2)[None, :, None]
    return (line[:, None] + normal * radius).astype(np.float32), normal.astype(np.float32)


class Cloud:
    def __init__(self):
        self.parts = []

    def add(self, place, kind: int, normal, color, gloss=0.0, glow=0.0) -> None:
        if place.size:
            self.parts.append((place, kind, normal, color, gloss, glow))

    def flatten(self, scene: Scene) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        places = [part[0].reshape(-1, 3) for part in self.parts]
        pixel, owner = scene.project(np.concatenate(places))
        traits = np.empty((len(owner), CHANNELS), np.float32)
        kinds = np.empty(len(owner), np.uint8)
        start = 0
        for (place, kind, normal, color, gloss, glow), flat in zip(self.parts, places):
            chosen = np.flatnonzero((owner >= start) & (owner < start + len(flat)))
            index = np.unravel_index(owner[chosen] - start, place.shape[:-1])
            start += len(flat)
            if not len(chosen):
                continue
            shape = place.shape[:-1]
            traits[chosen, NORMAL] = np.broadcast_to(np.asarray(normal, np.float32), place.shape)[index]
            traits[chosen, ALBEDO] = np.broadcast_to(np.asarray(color, np.float32), place.shape)[index]
            traits[chosen, DEPTH] = place[..., 2][index]
            traits[chosen, NOOK] = 1.0
            for channel, value in ((GLOSS, gloss), (GLOW, glow)):
                traits[chosen, channel] = np.broadcast_to(np.asarray(value, np.float32), shape)[index]
            kinds[chosen] = kind
        return pixel, traits, kinds


class Mist:
    def __init__(self, x: np.ndarray, y: np.ndarray):
        u, w = x / FRAME_WIDTH + 3, y / FRAME_WIDTH + 3
        first, second = fbm(u * 1.6, w * 1.6, 4, 21), fbm(u * 1.6 + 5.2, w * 1.6 + 1.3, 4, 23)
        self.wide = fbm(u * 1.5 + 1.4 * first, w * 1.1 + 1.2 * second, 4, 25)
        self.thin = fbm(u * 2.2 + 1.6 * second, w * 1.2 - 0.8 * first + 2, 4, 29)
        self.drift = fbm(u * 2, w * 2, 3, 31) - 0.5, fbm(u * 2 + 3.3, w * 2, 3, 37) - 0.5
        self.aura = np.zeros(x.shape, np.float32)
        for (left, top), (wide, tall), weight in SMOKE_CLOUDS:
            far = np.maximum(np.hypot(x - left, (y - top) * wide / tall) - wide, 0)
            self.aura += weight * np.exp(-far ** 2 / (2 * (SMOKE_REACH * FRAME_WIDTH) ** 2))
        self.aura = np.clip(self.aura, 0, 1.2)
        self.color = mix(tone(SMOKE_VIOLET), tone(SMOKE_BLUE), smoothstep(0.38, 0.62, fbm(u * 1.8 + 9, w * 1.8, 3, 43)))

    def light(self) -> np.ndarray:
        # Sis iki katmandır: geniş bir perde ve onun içinde ince, parlak kıvrımlar.
        c, s = math.cos(SMOKE_ANGLE), math.sin(SMOKE_ANGLE)
        along, across = self.drift
        veil = 0.5 + 0.5 * np.cos(TAU * SMOKE_LINES[0] * self.wide + 1.6 * (along * c + across * s) - SMOKE_ANGLE)
        wisp = (0.5 + 0.5 * np.cos(TAU * SMOKE_LINES[1] * self.thin + 1.4 * (across * c - along * s) - 2 * SMOKE_ANGLE)) ** 5
        strength = SMOKE_LIGHT * self.aura ** 1.6 * (0.12 + 0.55 * veil ** 2 + 0.40 * wisp * veil)
        light = self.color * strength[..., None] + HALO_LIGHT * self.aura[..., None] ** 2 * tone(HALO_COLOR)
        return light.astype(np.float32)


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.shift = np.array([width / 2, height / 2], np.float32) - np.array(CAMERA_CENTER, np.float32) * self.k
        self.density = self.k * DENSITY
        self.owner = np.zeros(width * height, np.int64)
        self.knot = np.array(KNOT, np.float32)
        self.axis = np.array([0, -math.cos(CONE_TILT), math.sin(CONE_TILT)], np.float32)
        self.depth_way = np.array([0, math.sin(CONE_TILT), math.cos(CONE_TILT)], np.float32)
        self.light = unit(LIGHT)
        self.half = unit(self.light + np.array([0, 0, 1], np.float32))
        self._build_spikes(np.random.default_rng((SEED, 1)))
        self._build_florets(np.random.default_rng((SEED, 2)))
        self._build_film(np.random.default_rng((SEED, 3)))
        self._build_twine()
        self._build_specks(np.random.default_rng((SEED, 4)))
        rows, cols = math.ceil(height / CELL_SAMPLES[1]), math.ceil(width / CELL_SAMPLES[0])
        x = (((np.arange(cols) + 0.5) * CELL_SAMPLES[0] - self.shift[0]) / self.k).astype(np.float32)
        y = (((np.arange(rows) + 0.5) * CELL_SAMPLES[1] - self.shift[1]) / self.k).astype(np.float32)
        self.mist = Mist(*np.meshgrid(x, y))

    def project(self, place: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        # Her pikselde kameraya en yakın nokta kalır (derinliğe göre sıralanıp üst üste yazılır).
        spot = np.floor(place[:, :2] * self.k + self.shift).astype(np.int32)
        inside = np.flatnonzero((spot >= 0).all(axis=1) & (spot[:, 0] < self.width) & (spot[:, 1] < self.height))
        depth = ((place[inside, 2] + 400) * 60).clip(0, 65535).astype(np.uint16)
        order = inside[np.argsort(depth, kind="stable")]
        pixel = spot[order, 1].astype(np.int64) * self.width + spot[order, 0]
        self.owner[pixel] = order
        keep = self.owner[pixel] == order
        return pixel[keep], order[keep]

    def _cone_radius(self, angle):
        return CONE_RADIUS[1] * (1 + CONE_SKEW[0] * np.cos(angle - CONE_SKEW[1]))

    def _build_spikes(self, rng: np.random.Generator) -> None:
        # Başaklar altın açıyla dağılır; her sap düğümden çıkıp külahın ağzından dışarı kıvrılır.
        order = (np.arange(SPIKES) + 0.5) / SPIKES
        theta = SPIKE_SPREAD * np.sqrt(order) * rng.uniform(0.94, 1.04, SPIKES)
        turn = np.arange(SPIKES) * GOLDEN + rng.normal(0, 0.12, SPIKES)
        step = 0.8 / self.density
        self.lines, self.heads = [], []
        places, normals, colors = [], [], []
        for i in range(SPIKES):
            th, ph = float(theta[i]), float(turn[i])
            side = math.cos(ph) * np.array([1, 0, 0], np.float32) + math.sin(ph) * self.depth_way
            share = math.sin(th) / math.sin(SPIKE_SPREAD)
            knot = self.knot + (rng.normal(0, 3.5), 0, rng.normal(0, 3.5))
            rim = self.knot + self.axis * CONE_HEIGHT * RIM_PASS + side * float(self._cone_radius(ph)) * STEM_ROOM * share
            lean = th * SPIKE_FLARE * (1 - SPIKE_UPRIGHT * math.sin(ph) ** 2)
            out = np.array([math.sin(lean) * math.cos(ph), -math.cos(lean), SPIKE_DEPTH * math.sin(lean) * math.sin(ph)])
            length = SPIKE_OUT[0] * (1 - SPIKE_OUT[1] * math.sin(lean) ** 2) * rng.uniform(*SPIKE_LENGTH)
            tip = rim + out * length
            bend = rim + out * length * 0.5 - (0, SPIKE_ARCH * math.sin(lean) ** 2, 0)
            middle = 0.5 * (knot + rim) - side * 0.12 * float(np.linalg.norm(rim - knot)) * share
            foot = np.array([KNOT[0] + FOOT_SPREAD * (tip[0] - KNOT[0]) + rng.normal(0, 5),
                             KNOT[1] + rng.uniform(*FOOT_DROP), -0.12 * tip[2] + rng.normal(0, 5)])
            low = knot + 0.5 * (foot - knot)
            line, s, length_at = arc_resample([foot, low, knot, middle, rim, bend, tip], step)
            at_knot = length_at[2 * SEGMENT]
            along = ((s - at_knot) / (s[-1] - at_knot)).astype(np.float32)
            head = HEAD_SHARE * length
            self.lines.append((line, s, along))
            self.heads.append(head)
            place, normal = tube(line, STEM_RADIUS, self.density)
            head_start = 1 - head / (s[-1] - at_knot)
            color = mix(tone(FOOT_COLOR), tone(STEM_COLOR), smoothstep(-0.12, 0.10, along))
            color = mix(color, tone(STEM_HEAD), smoothstep(head_start - 0.05, head_start + 0.15, along))
            inside = smoothstep(0.02, 0.25, along) * (1 - smoothstep(head_start - 0.30, head_start, along))
            color = color * (1 - (1 - STEM_INSIDE) * inside)[:, None]
            count = place.shape[1]
            places.append(place.reshape(-1, 3))
            normals.append(normal.reshape(-1, 3))
            colors.append(np.repeat(color, count, axis=0))
        self.stem_place, self.stem_normal = np.concatenate(places), np.concatenate(normals)
        self.stem_color = np.concatenate(colors)

    def _build_florets(self, rng: np.random.Generator) -> None:
        # Başak başı, sapın etrafında halkalar (whorl) hâlinde dizilmiş küçük çiçek kürelerinden oluşur.
        centers, sizes, colors, alongs = [], [], [], []
        for i, ((line, s, along), head) in enumerate(zip(self.lines, self.heads)):
            count = max(5, round(head / WHORL_GAP))
            share = (np.arange(count) / (count - 1)) ** WHORL_SPACING
            spots = s[-1] - 1.5 - head * share
            spot = np.stack([np.interp(spots, s, line[:, c]) for c in range(3)], -1)
            ahead = np.stack([np.interp(spots + 1.5, s, line[:, c]) for c in range(3)], -1)
            way = unit(ahead - spot)
            refer = np.where(np.abs(way[:, 2:]) > 0.8, np.array([1, 0, 0], np.float32), np.array([0, 0, 1], np.float32))
            first = unit(np.cross(way, refer))
            second = np.cross(way, first)
            angle = TAU * np.arange(WHORL_FLORETS)[None] / WHORL_FLORETS + 0.55 * np.arange(count)[:, None]
            angle = angle + rng.normal(0, 0.25, angle.shape)
            radius = (WHORL_RADIUS[1] + (WHORL_RADIUS[0] - WHORL_RADIUS[1]) * share ** 0.7)[:, None]
            center = (spot[:, None] + radius[..., None] * (np.cos(angle)[..., None] * first[:, None] + np.sin(angle)[..., None] * second[:, None])
                      + way[:, None] * radius[..., None] * WHORL_LIFT)
            size = (FLORET_SIZE[1] + (FLORET_SIZE[0] - FLORET_SIZE[1]) * share ** 0.6)[:, None] * rng.uniform(0.85, 1.15, angle.shape)
            body = mix(tone(FLORET_DEEP), tone(FLORET_BODY), rng.random(angle.shape) ** 0.8)
            color = mix(body, tone(FLORET_LILAC), 0.55 * smoothstep(0.55, 0.0, share)[:, None] * rng.uniform(0.6, 1.0, angle.shape))
            centers.append(np.concatenate([center.reshape(-1, 3), line[-1:] + way[:1] * 1.2]))
            sizes.append(np.concatenate([size.ravel(), [FLORET_SIZE[1] * 0.9]]))
            colors.append(np.concatenate([color.reshape(-1, 3), tone(FLORET_LILAC)[None] * 0.9]))
            alongs.append(np.concatenate([np.repeat(np.interp(spots, s, along), WHORL_FLORETS), [1.0]]))
        self.floret_center = np.concatenate(centers).astype(np.float32)
        self.floret_size = np.concatenate(sizes).astype(np.float32)
        self.floret_color = np.concatenate(colors).astype(np.float32)
        self.floret_along = np.concatenate(alongs).astype(np.float32)
        total = math.ceil(4 * math.pi * (FLORET_SIZE[0] * self.density) ** 2) + 12
        i = np.arange(total) + 0.5
        z = 1 - 2 * i / total
        ring = np.sqrt(1 - z ** 2)
        shell = np.stack([ring * np.cos(i * GOLDEN), ring * np.sin(i * GOLDEN), z], -1)
        self.template = shell[shell[:, 2] > -0.3].astype(np.float32)
        self.template_shade = (1 - FLORET_LIP + FLORET_LIP * 2 * np.clip(-self.template[:, 1], 0, 1)).astype(np.float32)

    def _cone_point(self, u: np.ndarray, angle: np.ndarray, radius: np.ndarray) -> np.ndarray:
        side = np.cos(angle)[..., None] * np.array([1, 0, 0], np.float32) + np.sin(angle)[..., None] * self.depth_way
        return self.knot + self.axis * (CONE_HEIGHT * u)[..., None] + radius[..., None] * side

    def _build_film(self, rng: np.random.Generator) -> None:
        # Selofan, kırışıklıklar eklenmiş eğik bir külahtır; ağzı köşeli, altı etek gibi açılır.
        cols = math.ceil(TAU * CONE_RADIUS[1] * 1.15 * self.density * 1.1)
        rows = math.ceil(CONE_HEIGHT * (1 + SKIRT) * self.density * 1.25)
        angle = np.linspace(0, TAU, cols, endpoint=False, dtype=np.float32)[None]
        u = np.linspace(-SKIRT, 1.0, rows, dtype=np.float32)[:, None]
        rim = self._cone_radius(angle)
        above = CONE_RADIUS[0] + (rim - CONE_RADIUS[0]) * np.maximum(u, 0) ** CONE_FLARE
        below = CONE_RADIUS[0] * (1 + SKIRT_FLARE * np.maximum(-u, 0) / SKIRT)
        radius = np.where(u >= 0, above, below)
        crease = np.zeros_like(radius)
        for _ in range(CREASES):
            folds, slope, offset, size = rng.integers(4, 15), rng.uniform(-2.5, 2.5), rng.random(), rng.uniform(0.5, 1.0)
            crease = crease + size * (triangle(folds * angle / TAU + slope * u + offset) - 0.5)
        radius = radius * (1 + CREASE_DEPTH * crease * np.clip(np.abs(u) * 5, 0, 1))
        place = self._cone_point(np.broadcast_to(u, radius.shape), np.broadcast_to(angle, radius.shape), radius)
        normal = surface_normals(place)
        corners = rng.uniform(0, TAU) + TAU * (np.arange(RIM_CORNERS) + rng.uniform(-0.2, 0.2, RIM_CORNERS)) / RIM_CORNERS
        heights = rng.uniform(0.55, 1.0, RIM_CORNERS)
        gap = np.abs((angle[..., None] - corners + math.pi) % TAU - math.pi)
        pointy = (heights * np.clip(1 - gap / (TAU / RIM_CORNERS), 0, 1) ** 1.4).max(axis=-1)
        bottom = (np.roll(heights, 2) * np.clip(1 - np.abs((angle[..., None] - corners - 0.5 + math.pi) % TAU - math.pi) / (TAU / RIM_CORNERS), 0, 1)).max(axis=-1)
        keep = (u <= 1 - RIM_DEPTH * (1 - pointy)) & (u >= -SKIRT * (1 - SKIRT_CUT * (1 - bottom)))
        self.film_place, normal = place[keep].astype(np.float32), normal[keep]
        pixel, owner = self.project(self.film_place)
        color, alpha = self._film_shade(normal[owner])
        self.film = pixel, color, alpha, self.film_place[owner, 2]

    def _film_shade(self, normal: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        facing = np.abs(normal @ self.light)
        shine = np.clip(normal @ self.half, 0, 1)
        spec = shine ** FILM_SHARP
        edge = (1 - np.clip(normal[:, 2], 0, 1)) ** 2
        color = (tone(FILM_COLOR) * (FILM_AMBIENT + FILM_DIFFUSE * facing + FILM_SHEEN * shine ** 4)[:, None]
                 + tone(FILM_SHINE) * (FILM_SPEC * spec + FILM_EDGE * edge)[:, None])
        alpha = np.clip(FILM_ALPHA + FILM_EDGE_ALPHA * edge + FILM_SPEC_ALPHA * spec, 0, FILM_OPAQUE)
        return color.astype(np.float32), alpha.astype(np.float32)

    def _build_twine(self) -> None:
        # Sicim düğüme sarmal olarak dolanır, sonra fiyonk halkaları ve iki uç olarak sarkar.
        turn = np.linspace(0, TAU * TWINE_TURNS, math.ceil(TAU * TWINE_TURNS * 26 * self.density))
        offset = TWINE_BAND * (turn / (TAU * TWINE_TURNS) - 0.5)
        helix = self.knot + self.axis * offset[:, None] - (0, 0, 0)
        side = np.cos(turn)[:, None] * np.array([1, 0, 0], np.float32) + np.sin(turn)[:, None] * self.depth_way
        helix = (helix + (CONE_RADIUS[0] + TWINE_RADIUS + 0.5) * side).astype(np.float32)
        tie = self.knot + np.array([TWINE_KNOT[0], TWINE_KNOT[1], CONE_RADIUS[0] + TWINE_KNOT[2]], np.float32)
        pieces = [helix]
        for ring in BOW_RINGS + TWINE_TAILS:
            line, _, _ = arc_resample(tie + np.array(ring, np.float32), 0.8 / self.density)
            pieces.append(line)
        self.tag_hook = tie + np.array(TWINE_TAILS[0][-1], np.float32)
        places, normals = [], []
        for piece in pieces:
            place, normal = tube(piece, TWINE_RADIUS, self.density)
            places.append(place.reshape(-1, 3))
            normals.append(normal.reshape(-1, 3))
        self.twine_place, self.twine_normal = np.concatenate(places), np.concatenate(normals)
        twist = np.concatenate([np.repeat(np.linspace(0, 40 * len(p), len(p)), places[k].shape[0] // len(p)) for k, p in enumerate(pieces)])
        self.twine_shade = (0.82 + 0.18 * np.sin(twist / 3.0)).astype(np.float32)

    def _build_specks(self, rng: np.random.Generator) -> None:
        # Arka plandaki yıldızlar, başaklardan yükselen koku zerreleri ve dört köşeli parıltılar.
        self.star_place = np.stack([rng.uniform(-260, FRAME_WIDTH + 260, STARS), rng.uniform(-120, 1560, STARS)], -1)
        self.star_size, light = rng.uniform(0.5, 1.2, STARS), rng.uniform(0.3, 1.0, STARS) ** 2
        rate, offset = rng.integers(1, 4, STARS), rng.random(STARS)
        self.star_light = STAR_LIGHT * light * (0.55 + 0.45 * np.sin(TAU * (rate * WAVE_SHIFT + offset)))
        top = np.flatnonzero(self.floret_along > 0.72)
        start = self.floret_center[rng.choice(top, SCENT), :2]
        rate, offset = rng.integers(1, 3, SCENT), rng.random(SCENT)
        rise, drift = rng.uniform(*SCENT_RISE, SCENT), rng.uniform(-1, 1, SCENT) * SCENT_DRIFT
        curl, twirl = rng.uniform(*SCENT_CURL, SCENT), rng.random(SCENT)
        self.scent_size = SCENT_SIZE[0] + (SCENT_SIZE[1] - SCENT_SIZE[0]) * rng.random(SCENT) ** 2
        climb = (rate * WAVE_SHIFT + offset) % 1.0
        self.scent_place = np.stack([start[:, 0] + drift * climb + curl * climb * np.sin(TAU * (1.4 * climb + twirl)),
                                     start[:, 1] - rise * climb], -1)
        self.scent_light = SCENT_LIGHT * np.sin(math.pi * climb) ** 1.4 * (0.6 + 0.4 * np.sin(TAU * (3 * climb + twirl)))
        rng.choice(top, 90)
        rng.random(450)  # rastgele sayı sırası korunur; parıltıların yerleri değişmesin
        spots = []
        for number in range(SPARKLES):
            if number % 4 == 3:
                spots.append(self.film_place[rng.integers(len(self.film_place)), :2])
            else:
                spots.append(self.floret_center[rng.choice(top), :2] + rng.normal(0, 4, 2))
        self.sparkle_place = np.array(spots, np.float32)
        offset, rate = rng.random(SPARKLES), rng.integers(*SPARKLE_RATE, SPARKLES)
        self.sparkle_reach = SPARKLE_REACH[0] + (SPARKLE_REACH[1] - SPARKLE_REACH[0]) * rng.random(SPARKLES) ** 1.6
        self.sparkle_glow = (0.5 + 0.5 * np.cos(TAU * (rate * WAVE_SHIFT + offset))) ** SPARKLE_SHARPNESS

    def _stems(self, cloud: Cloud) -> None:
        cloud.add(self.stem_place, STEM_M, self.stem_normal, self.stem_color, 0.15, 0.0)

    def _florets(self, cloud: Cloud) -> None:
        place = self.floret_center[:, None] + self.floret_size[:, None, None] * self.template[None]
        color = self.floret_color[:, None] * self.template_shade[None, :, None]
        cloud.add(place.astype(np.float32), FLORET_M, self.template[None], color, 0.25, FLORET_GLOW)

    def _twine(self, cloud: Cloud) -> None:
        color = tone(TWINE_COLOR) * self.twine_shade[:, None]
        cloud.add(self.twine_place, TWINE_M, self.twine_normal, color, 0.2, 0.0)

    def _base(self):
        cloud = Cloud()
        self._stems(cloud)
        self._florets(cloud)
        self._twine(cloud)
        pixel, traits, kind = cloud.flatten(self)
        # Komşularından daha geride kalan noktalar kararır: başakların arasındaki kuytular gölgelenir.
        depth = np.full(self.width * self.height, NOOK_FLOOR, np.float32)
        depth[pixel] = traits[:, DEPTH]
        around = soft_blur(depth.reshape(self.height, self.width), max(1, round(NOOK_RADIUS * self.k / 1.7))).ravel()
        traits[:, NOOK] = 1 - NOOK_DARK * smoothstep(0, NOOK_DEPTH, around[pixel] - traits[:, DEPTH])
        return pixel, self._shade(traits, kind), kind, traits[:, DEPTH].copy()

    def _shade(self, traits: np.ndarray, kind: np.ndarray) -> np.ndarray:
        normal, albedo, nook = traits[:, NORMAL], traits[:, ALBEDO], traits[:, NOOK]
        lit = np.clip((normal @ self.light + DIFFUSE_WRAP) / (1 + DIFFUSE_WRAP), 0, 1)
        light = (KEY_LIGHT * lit * (0.30 + 0.70 * nook))[:, None] * tone(KEY_COLOR)
        light += (AMBIENT * nook)[:, None] * tone(AMBIENT_COLOR)
        hue = albedo / np.maximum(albedo.max(axis=1, keepdims=True), 1e-3)
        rim = RIM_LIGHT * (1 - np.clip(normal[:, 2], 0, 1)) ** RIM_POWER * (0.35 + 0.65 * nook)
        shine = traits[:, GLOSS] * np.clip(normal @ self.half, 0, 1) ** 18 * KEY_LIGHT * nook
        color = albedo * light + rim[:, None] * tone(RIM_COLOR) * (0.3 + 0.7 * hue) + shine[:, None] * tone(KEY_COLOR)
        return color + traits[:, GLOW, None] * tone(GLOW_COLOR) * (0.4 + 0.6 * hue)

    def breeze(self, x, y):
        # Başakların üst kısmı yana kayar; düğümün altı yerinde kalır.
        weight = smoothstep(SWAY_FROM, SWAY_FULL, y)
        bend = SWAY_BEND - SWAY_LAG * TAU * x
        across = SWAY * weight * (np.sin(bend) + 0.3 * np.sin(2 * bend + 1.3))
        return across, SWAY_DIP * across * (x - KNOT[0]) / 300

    def _sway(self, image, kind, depth):
        rows = np.flatnonzero(kind.any(axis=1))
        cols = np.flatnonzero(kind.any(axis=0))
        if not len(rows):
            return image, kind, depth
        slack = math.ceil(1.6 * SWAY * self.k) + 2
        top, bottom = max(0, rows[0] - slack), min(self.height, round(SWAY_FROM * self.k + self.shift[1]) + 2)
        left, right = max(0, cols[0] - slack), min(self.width, cols[-1] + slack + 1)
        if bottom <= top:
            return image, kind, depth
        y, x = np.arange(top, bottom, dtype=np.float32), np.arange(left, right, dtype=np.float32)
        shrink = 6
        gy, gx = y[::shrink], x[::shrink]
        mx, my = self.breeze(((gx - self.shift[0]) / self.k)[None], ((gy - self.shift[1]) / self.k)[:, None])
        mx, my = np.broadcast_arrays(mx * self.k, my * self.k)
        row, col = np.minimum(np.arange(len(y)) // shrink, len(gy) - 1), np.minimum(np.arange(len(x)) // shrink, len(gx) - 1)
        fy = ((np.arange(len(y)) % shrink) / shrink)[:, None]
        fx = ((np.arange(len(x)) % shrink) / shrink)[None]
        row2, col2 = np.minimum(row + 1, len(gy) - 1), np.minimum(col + 1, len(gx) - 1)
        moves = []
        for field in (mx, my):
            upper = field[row][:, col] * (1 - fx) + field[row][:, col2] * fx
            lower = field[row2][:, col] * (1 - fx) + field[row2][:, col2] * fx
            moves.append(upper * (1 - fy) + lower * fy)
        sx = np.clip(x[None] - moves[0], 0, self.width - 1.01).ravel()
        sy = np.clip(y[:, None] - moves[1], 0, self.height - 1.01).ravel()
        ix, iy = sx.astype(np.int64), sy.astype(np.int64)
        fx, fy = (sx - ix)[:, None].astype(np.float32), (sy - iy)[:, None].astype(np.float32)
        base, flat = iy * self.width + ix, image.reshape(-1, 3)
        upper = flat.take(base, axis=0) * (1 - fx) + flat.take(base + 1, axis=0) * fx
        lower = flat.take(base + self.width, axis=0) * (1 - fx) + flat.take(base + self.width + 1, axis=0) * fx
        size = (bottom - top, right - left)
        near = base + (fx[:, 0] > 0.5) + self.width * (fy[:, 0] > 0.5)
        image, kind, depth = image.copy(), kind.copy(), depth.copy()
        image[top:bottom, left:right] = (upper * (1 - fy) + lower * fy).reshape(*size, 3)
        kind[top:bottom, left:right] = kind.ravel().take(near).reshape(size)
        depth[top:bottom, left:right] = depth.ravel().take(near).reshape(size)
        return image, kind, depth

    def _tag(self, image, kind, depth) -> None:
        # Kâğıt etiket, sicimin kısa ucuna asılı, köşeleri kesik ve hafif bükülmüş bir yüzeydir.
        width, tall = TAG_SIZE
        u = np.linspace(-width / 2, width / 2, math.ceil(width * self.density * 1.3), dtype=np.float32)[None]
        v = np.linspace(0, tall, math.ceil(tall * self.density * 1.3), dtype=np.float32)[:, None]
        c, s = math.cos(TAG_ANGLE), math.sin(TAG_ANGLE)
        w = v - TAG_HOLE
        z = self.tag_hook[2] + TAG_YAW * u + 2.5 * np.sin(math.pi * v / tall)
        place = np.stack(np.broadcast_arrays(self.tag_hook[0] + u * c + w * s, self.tag_hook[1] - u * s + w * c, z), -1).astype(np.float32)
        normal = surface_normals(place)
        keep = (np.abs(u) - (width / 2 - TAG_CHAMFER) <= v) & (u ** 2 + w ** 2 > 3.2 ** 2)
        border = 1 - 0.22 * smoothstep(width / 2 - 3, width / 2, np.abs(u)) - 0.22 * smoothstep(tall - 3, tall, v)
        color = tone(TAG_COLOR) * np.broadcast_to(border, keep.shape)[..., None]
        cloud = Cloud()
        cloud.add(place[keep], TAG_M, normal[keep], color[keep], 0.3, 0.0)
        pixel, traits, kinds = cloud.flatten(self)
        front = traits[:, DEPTH] > depth.ravel()[pixel]
        pixel, traits = pixel[front], traits[front]
        image.reshape(-1, 3)[pixel] = self._shade(traits, kinds[front])
        kind.reshape(-1)[pixel] = TAG_M
        depth.reshape(-1)[pixel] = traits[:, DEPTH]

    def _film(self, image, kind, depth) -> None:
        # Selofan yarı saydamdır: arkasındaki renk alfa oranında görünür, üstüne parlaklık eklenir.
        pixel, color, alpha, far = self.film
        flat, kinds = image.reshape(-1, 3), kind.reshape(-1)
        front = far > depth.reshape(-1)[pixel]
        pixel, color, alpha = pixel[front], color[front], alpha[front]
        behind = flat[pixel]
        mixed = behind * (1 - alpha[:, None]) + color
        flat[pixel] = mixed
        over = (kinds[pixel] <= SMOKE_M) | (color @ LUMA > behind @ LUMA * (1 - alpha))
        kinds[pixel[over]] = WRAP_M

    def render(self):
        pixel, lit, kinds, depths = self._base()
        image = np.zeros((self.width * self.height, 3), np.float32)
        kind = np.zeros(self.width * self.height, np.uint8)
        depth = np.full(self.width * self.height, NOOK_FLOOR, np.float32)
        image[pixel] = lit
        kind[pixel], depth[pixel] = kinds, depths
        shape = (self.height, self.width)
        image, kind, depth = self._sway(image.reshape(*shape, 3), kind.reshape(shape), depth.reshape(shape))
        self._tag(image, kind, depth)
        self.image, self.kind = image.reshape(-1, 3), kind.reshape(-1)
        self._smoke()
        self._stars()
        self._film(image, kind, depth)
        scent = self._scent()
        self._sparkle()
        return image, kind, SPIKES, scent

    def _spot(self, x: float, y: float, reach: int):
        left, right = max(0, int(x) - reach), min(self.width, int(x) + reach + 1)
        top, bottom = max(0, int(y) - reach), min(self.height, int(y) + reach + 1)
        if left >= right or top >= bottom:
            return None
        dx, dy = np.abs(np.arange(left, right) + 0.5 - x)[None], np.abs(np.arange(top, bottom) + 0.5 - y)[:, None]
        return dx, dy, (np.arange(top, bottom)[:, None] * self.width + np.arange(left, right)).ravel()

    def _dot(self, place, size: float, light: float, color: np.ndarray, kind: int = SCENT_M, empty_only: bool = False) -> None:
        x, y = np.asarray(place[:2]) * self.k + self.shift
        size = max(0.75, size * self.k)
        spot = self._spot(x, y, math.ceil(2.5 * size))
        if spot:
            dx, dy, target = spot
            glow = (light * np.exp(-(dx ** 2 + dy ** 2) / size ** 2)).ravel().astype(np.float32)
            if empty_only:
                glow = glow * (self.kind[target] <= SMOKE_M)
            self.image[target] += glow[:, None] * color
            self.kind[target[glow > 0.22]] = kind

    def _stars(self) -> None:
        for i in np.flatnonzero(self.star_light > 0.03):
            self._dot(self.star_place[i], self.star_size[i], float(self.star_light[i]), tone(STAR_COLOR), STAR_M, True)

    def _scent(self) -> float:
        light = self.scent_light
        for i in np.flatnonzero(light > 0.04):
            self._dot(self.scent_place[i], self.scent_size[i], float(light[i]), tone(SCENT_COLOR))
        return min(1.0, float(light.sum()) / (0.5 * SCENT * SCENT_LIGHT))

    def _smoke(self) -> None:
        mist = self.mist.light()
        mist = np.repeat(np.repeat(mist, CELL_SAMPLES[1], 0)[:self.height], CELL_SAMPLES[0], 1)[:, :self.width].reshape(-1, 3)
        empty = np.flatnonzero((self.kind == NONE_M) & (mist.max(axis=1) > 0.01))
        self.image[empty] += mist[empty]
        self.kind[empty] = SMOKE_M

    def _sparkle(self) -> None:
        glow = self.sparkle_glow
        dx, dy = self.breeze(self.sparkle_place[:, 0], self.sparkle_place[:, 1])
        for i in np.flatnonzero(glow > 0.03):
            x, y = (self.sparkle_place[i] + (dx[i], dy[i])) * self.k + self.shift
            self._star(x, y, self.sparkle_reach[i], float(glow[i]), tone(SPARKLE_COLOR))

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
        image, kind, spikes, scent = self.scene.render()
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
        self._draw_hud(spikes, scent, int((char != self.blank).sum()))
        return self.canvas

    def _draw_hud(self, spikes: int, scent: float, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),
                 (f"lavender spikes {spikes:3d}   scent {scent:4.0%}", HUD_DIM),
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
