from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (0, 0, 0)
SEED = 31
VIEW_WIDTH = 1.0

FRAME_WIDTH = 690.0
CAMERA_CENTER = (388.0, 795.0)
BOUQUET_TILT = -0.0259  # buketin eğimi (radyan)
BOUQUET_SHIFT = (0.0, 6.28)  # buketin kayması
SPRITE_DETAIL = 1.25
SUPERSAMPLE = 2

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.66
BRIGHTNESS = 1.30
SHARPNESS = 0.75
GLOW_INTENSITY = 0.871
GLOW_TINT = 0.28
EDGE_CONTRAST, EDGE_SHARE = 0.09, 0.30
EDGE_FILL = 0.35
EDGE_LIGHT = 1.10
DARKEST_LETTER = 0.035
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"
HUD_SIZE, HUD_MARGIN = 26, 56
USERNAME = "diamondart.dev"
HUD_COLOR = (225, 225, 230)
HUD_DIM = (132, 110, 114)

KNOT = (243.0, 965.0)
LIGHT = (-0.42, -0.76, 0.50)
# Şakayıklar: (x, y, boy, eğim x, eğim y, dönüş, düzlemdeki eğim)
FLOWERS = (
    (424.22, 551.57, 82.0, 0.06, -0.42, 0.4, -0.0360),
    (306.33, 621.40, 82.0, -0.16, -0.62, 1.9, 0.0243),
    (537.57, 613.53, 85.0, 0.74, -0.30, 3.1, 0.0202),
    (416.65, 714.91, 83.0, 0.46, 0.02, 5.0, -0.0374),
)
PETAL_LAYERS = ((0.00, 3), (0.20, 4), (0.42, 5), (0.63, 6), (0.83, 6), (1.00, 6))
PETAL_RUFFLE = 0.085
FOLD_SHADOW = 0.62

PAPER_BACK = (
    (((282, 575), (358, 448), (438, 453), (476, 570)), (176, 104, 98), (244, 178, 164), 0.80, 0.55),
    (((226, 640), (245, 578), (278, 508), (345, 548)), (150, 104, 98), (232, 190, 174), 0.82, 0.50),
    (((480, 620), (600, 648), (687, 642), (590, 742), (540, 830)), (138, 98, 104), (242, 208, 210), 0.86, 0.52),
    (((222, 650), (262, 590), (400, 560), (530, 640), (548, 790)), (84, 30, 30), (168, 76, 68), 0.88, 0.28),
)
PAPER_FRONT = (
    (((300, 972), (355, 977), (470, 905), (582, 822), (566, 792), (420, 845)), (132, 92, 100), (222, 178, 180), 0.84, 0.46),
    (((254, 806), (306, 832), (318, 822), (573, 730), (598, 780), (560, 806)), (146, 106, 112), (236, 196, 196), 0.80, 0.50),
    (((197, 925), (161, 820), (181, 700), (165, 601), (262, 584)), (188, 78, 72), (255, 196, 178), 0.90, 0.60),
)
PAPER_SKIRT = (((200, 946), (135, 998), (95, 1045), (90, 1075), (116, 1142), (190, 1157), (245, 1132),
                (279, 1078), (274, 985)), (136, 92, 98), (240, 188, 186), 0.84, 0.50)
PAPER_APRON = (((206, 957), (150, 1003), (134, 1062), (196, 1078), (236, 1050), (266, 1010)),
               (178, 104, 108), (250, 190, 188), 0.46, 0.56)
PAPER_CREASES = 7

STEMS = (
    ((250, 955), (330, 800), (424, 580), 5.0),
    ((246, 955), (290, 820), (315, 660), 4.6),
    ((254, 955), (400, 820), (530, 650), 5.0),
    ((252, 955), (330, 860), (415, 740), 4.6),
    ((248, 955), (300, 820), (362, 690), 3.6),
    ((250, 955), (340, 840), (470, 680), 3.6),
)
LOWER_STEMS = (
    ((244, 968), (212, 1060), (120, 1160), 5.4),
    ((240, 968), (222, 1060), (180, 1139), 5.6),
    ((246, 968), (222, 1040), (174, 1108), 4.4),
    ((249, 968), (238, 1040), (212, 1108), 4.2),
)
LEAVES = (
    ((322, 850), (296, 792), (258, 806), 12.0),
    ((338, 800), (330, 750), (352, 712), 9.0),
    ((300, 830), (280, 770), (292, 716), 8.5),
    ((400, 800), (440, 776), (486, 790), 13.0),
    ((440, 720), (474, 690), (480, 648), 12.0),
    ((350, 820), (376, 776), (372, 742), 11.0),
)
LEAF_TILTS = (-0.0518, -0.0007, 0.0520, -0.0127, -0.0487, 0.0253)  # yaprakların eğimi (radyan)
FILLERS = (
    (496.42, 689.21, 20, -0.0495), (523.01, 713.00, 22, -0.0327), (505.09, 735.53, 19, 0.0141),
    (479.86, 714.86, 18, 0.0480), (537.60, 737.77, 17, 0.0377), (514.79, 757.20, 16, -0.0072),
    (478.19, 744.93, 16, -0.0455), (494.93, 768.82, 14, -0.0420), (534.43, 700.38, 16, 0.0002),
    (453.38, 641.08, 16, 0.0422), (465.53, 654.34, 13, 0.0454), (440.31, 655.09, 12, 0.0069),
    (353.48, 772.89, 18, -0.0379), (370.50, 792.68, 17, -0.0479), (388.73, 810.93, 16, -0.0138),
    (358.43, 804.59, 14, 0.0330), (400.64, 796.17, 14, 0.0494), (341.57, 750.11, 13, 0.0205),
    (282.04, 690.80, 12, -0.0273), (296.85, 710.20, 14, -0.0500), (285.19, 743.15, 13, -0.0267),
    (309.40, 767.50, 14, 0.0212), (301.17, 784.98, 12, 0.0496), (417.87, 812.76, 14, 0.0324),
    (461.02, 792.82, 14, -0.0145), (441.58, 805.03, 13, -0.0481),
)
SPRIGS = (
    ((350, 585), (282, 452), 7, 3.4, 0),
    ((385, 560), (352, 462), 8, 5.0, 1),
    ((262, 615), (178, 528), 7, 4.4, 0),
    ((440, 520), (404, 440), 5, 7.5, 1),
    ((488, 560), (478, 462), 6, 8.5, 1),
    ((500, 560), (556, 478), 7, 9.5, 1),
    ((560, 640), (634, 566), 7, 3.8, 0),
)
SPRIG_TILTS = (-0.0437, -0.0309, 0.0315, 0.0826, -0.0269, -0.0919, 0.0121)  # dalların eğimi (radyan)
BOW_RINGS = (
    (((0, 0), (-22, -14), (-54, -12), (-72, 6), (-56, 18), (-26, 12), (0, 3)), 8.5, (0.45, 0.89), 0.4),
    (((0, 0), (20, -16), (46, -22), (64, -8), (52, 8), (24, 9), (0, 3)), 8.0, (0.30, 0.95), 1.4),
)
TAILS = (
    (((0, 2), (-34, 18), (-72, 46), (-88, 84), (-84, 122)), 8.0, (4.970, 3.256)),
    (((6, 4), (18, 60), (17, 130), (22, 208), (44, 274)), 7.0, (0.286, 4.856)),
    (((8, 2), (62, 30), (92, 96), (116, 164), (176, 228), (268, 262)), 7.6, (1.686, 6.256)),
)
BOW_TILT = -0.0269  # fiyonkun eğimi (radyan)
RIBBON_WAVE = 15.0  # kurdele uçlarının dalga genliği
SHEEN, SHEEN_DEPTH = 1.714, 0.26  # yüzeylerdeki ışık dalgalarının kayması ve derinliği

# Buketin üstünde süzülen yapraklar: (konum, boy, (eğim x, eğim y, dönüş), ışık, opaklık)
BACK_PETALS = (
    ((298.2, 346.7), 30.36, (0.738, 0.495, 6.107), 0.668, 1.0),
    ((426.5, 340.5), 31.35, (-0.656, 1.050, 4.312), 0.905, 1.0),
    ((392.3, 290.3), 39.37, (-0.558, -0.006, 1.375), 0.904, 1.0),
    ((594.0, 254.2), 44.30, (0.394, 0.047, 1.279), 0.822, 1.0),
    ((370.2, 304.0), 30.82, (-0.327, 1.077, 4.342), 0.889, 1.0),
    ((333.0, 374.6), 37.76, (-0.029, -0.296, 5.951), 0.838, 1.0),
    ((312.5, 193.3), 48.48, (0.506, 0.018, 1.496), 0.801, 1.0),
    ((586.6, 81.9), 6.44, (-0.634, 0.556, 2.395), 0.947, 1.0),
    ((383.9, 485.6), 8.04, (0.209, 1.033, 4.679), 0.724, 0.523),
    ((630.4, -79.2), 13.97, (0.428, 1.198, 3.826), 0.820, 0.616),
    ((368.0, 517.2), 3.94, (-0.096, 0.643, 2.338), 0.993, 0.532),
    ((459.0, 7.0), 12.54, (-0.071, 0.224, 6.070), 0.957, 0.951),
    ((448.4, 475.9), 13.31, (-0.750, -0.292, 5.714), 0.768, 1.0),
)
FRONT_PETALS = (
    ((264.9, 570.4), 13.18, (0.263, 1.061, 0.163), 0.772, 0.248),
    ((630.9, 219.5), 44.70, (0.018, 0.916, 2.687), 0.686, 1.0),
    ((303.6, 161.5), 32.30, (0.271, -0.231, 0.297), 0.831, 1.0),
    ((390.6, 604.3), 34.56, (0.564, 1.139, 0.452), 0.786, 1.0),
    ((710.3, -58.8), 49.57, (0.067, -0.288, 5.241), 0.952, 0.111),
    ((474.1, 596.6), 24.99, (-0.345, -0.071, 3.890), 0.992, 1.0),
    ((296.5, 347.4), 36.83, (-0.583, 1.041, 0.052), 0.772, 1.0),
    ((211.9, 345.3), 31.76, (-0.013, 1.170, 0.202), 0.810, 1.0),
    ((621.8, 460.6), 40.53, (-0.350, -0.123, 1.658), 0.813, 1.0),
    ((498.6, 478.9), 26.81, (0.202, -0.048, 2.759), 0.772, 1.0),
    ((329.0, 373.4), 45.43, (-0.721, 0.797, 0.678), 0.776, 1.0),
    ((667.7, 382.8), 32.46, (-0.276, 0.527, 4.446), 0.908, 1.0),
    ((514.2, 310.0), 27.20, (-0.455, 0.105, 3.568), 0.779, 1.0),
    ((308.3, 415.4), 36.19, (0.119, -0.217, 1.452), 0.897, 1.0),
    ((462.9, 275.0), 42.85, (-0.482, 0.832, 5.210), 0.938, 1.0),
    ((335.6, 559.1), 25.71, (0.625, 1.092, 1.486), 0.946, 1.0),
    ((300.7, 278.4), 41.26, (-0.664, 0.945, 5.730), 0.691, 1.0),
    ((519.8, 397.9), 37.49, (0.567, 0.980, 3.065), 0.742, 1.0),
    ((487.1, 362.6), 24.16, (0.233, 1.103, 3.902), 0.786, 1.0),
    ((271.8, 382.2), 46.38, (0.168, -0.202, 1.659), 0.891, 1.0),
    ((537.7, 336.8), 26.06, (0.273, 1.038, 0.989), 0.679, 1.0),
    ((446.0, 299.2), 24.38, (0.656, 0.986, 0.434), 0.858, 1.0),
    ((455.4, 324.8), 36.26, (-0.619, 0.769, 2.393), 0.857, 1.0),
    ((533.6, 564.3), 12.05, (0.274, 0.507, 2.008), 0.821, 1.0),
    ((340.3, -55.7), 11.13, (0.055, 0.878, 0.739), 0.862, 0.0),
    ((220.2, 230.3), 9.40, (-0.707, 1.119, 0.474), 0.948, 1.0),
    ((332.5, 608.1), 12.51, (0.749, 0.127, 3.969), 0.803, 1.0),
    ((382.8, 401.4), 6.58, (-0.664, 1.200, 1.358), 0.817, 1.0),
    ((548.4, 69.2), 6.44, (0.151, 0.107, 4.363), 0.706, 0.087),
    ((446.0, 263.6), 12.86, (0.705, -0.043, 0.862), 0.960, 1.0),
    ((376.9, 543.5), 6.73, (-0.556, 1.200, 3.857), 0.675, 1.0),
    ((585.1, 404.6), 6.98, (-0.581, -0.184, 1.636), 0.773, 1.0),
    ((199.1, 210.8), 14.29, (0.182, 1.043, 6.250), 0.899, 1.0),
    ((528.1, 555.2), 14.25, (0.707, -0.027, 0.639), 0.863, 1.0),
    ((601.5, 304.0), 12.70, (-0.642, 0.117, 2.974), 0.673, 1.0),
    ((161.0, 92.3), 6.25, (0.248, -0.087, 1.569), 0.916, 0.976),
    ((348.2, 483.9), 8.47, (0.688, 1.200, 0.882), 0.944, 1.0),
    ((257.8, 587.8), 13.51, (-0.679, -0.275, 6.121), 0.908, 1.0),
    ((598.1, 210.1), 8.36, (-0.493, 0.314, 3.217), 0.927, 1.0),
)
PETAL_SLIM = 0.78
SPARKLES, AIR_SPARKLES = 44, 24
SPARKLE_REACH = (11.0, 29.0)
SPARKLE_WIDTH = 1.1
SPARKLE_LIGHT = 2.5
SPARKLE_SHARPNESS = 7.0
DUST_COUNT = 170
DUST_SIZE = (0.8, 2.8)

PETAL_DEEP = (150, 26, 46)
PETAL_BODY = (238, 92, 106)
PETAL_PALE = (255, 164, 160)
PETAL_WARM = (238, 112, 66)
PETAL_VEIN = (168, 52, 64)
RIM_PALE = (255, 226, 214)
RIM_WARM = (255, 168, 146)
PAPER_LINE = (140, 52, 60)
PAPER_WARM = (232, 110, 100)
STEM_DARK, STEM_LIGHT = (38, 44, 24), (126, 134, 76)
TWIG_DARK, TWIG_LIGHT = (78, 46, 44), (168, 116, 104)
LEAF_DARK, LEAF_LIGHT = (34, 54, 40), (148, 168, 122)
FILLER_DARK, FILLER_LIGHT = (116, 52, 92), (240, 186, 214)
BUD_PINK, BUD_PALE = (255, 168, 172), (255, 232, 226)
RIBBON_DARK = (120, 38, 72)
RIBBON_BODY = (226, 110, 152)
RIBBON_LIGHT = (255, 172, 200)
RIBBON_SHINE = (255, 226, 236)
SPARKLE_COLOR = (255, 238, 232)
DUST_COLORS = ((255, 206, 200), (255, 240, 236), (255, 196, 160))

BLOOM_SCALE = 4
BLOOM_RADII = (2, 6, 18)
BLOOM_GAINS = (0.24, 0.20, 0.17)
BLOOM_THRESHOLD = 0.36
BLOOM_CEILING = 1.0
BLOOM_TINT = (1.0, 0.62, 0.60)

NONE_M, PETAL_M, STEM_M, LEAF_M, PAPER_M, RIBBON_M, FILLER_M, SPARK_M = range(8)
WORDS = {
    PETAL_M: "peonypetalbloomblush",
    STEM_M: "stem",
    LEAF_M: "leaf",
    RIBBON_M: "ribbonsatin",
    FILLER_M: "blossom",
    SPARK_M: "*+\u00b7",
}
PAPER_STROKES = "\\|/"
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


def unit(vector) -> np.ndarray:
    vector = np.asarray(vector, np.float32)
    return vector / np.linalg.norm(vector)


def curve(points, t: np.ndarray) -> np.ndarray:
    points = np.asarray(points, np.float32)
    padded = np.vstack([2 * points[0] - points[1], points, 2 * points[-1] - points[-2]])
    place = np.clip(t, 0.0, 1.0) * (len(points) - 1)
    index = np.minimum(place.astype(np.int64), len(points) - 2)
    f = (place - index)[..., None]
    a, b, c, d = (padded[index + k] for k in range(4))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def bezier(start, control, end, t: np.ndarray) -> np.ndarray:
    start, control, end = (np.asarray(p, np.float32) for p in (start, control, end))
    t = t[..., None]
    return (1 - t) ** 2 * start + 2 * t * (1 - t) * control + t ** 2 * end


def sideways(line: np.ndarray) -> np.ndarray:
    along = np.gradient(line, axis=0)
    side = np.stack([-along[:, 1], along[:, 0]], -1)
    return side / np.maximum(np.linalg.norm(side, axis=1, keepdims=True), 1e-6)


def surface_normals(position: np.ndarray) -> np.ndarray:
    normal = np.cross(np.gradient(position, axis=0), np.gradient(position, axis=1))
    normal /= np.maximum(np.linalg.norm(normal, axis=-1, keepdims=True), 1e-9)
    return normal * np.where(normal[..., 2:] < 0, -1.0, 1.0)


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


class Sprite:
    def __init__(self, image: np.ndarray, kind: np.ndarray, low, detail: float):
        self.height, self.width = kind.shape
        self.image = image.reshape(-1, 7)
        self.kind = kind.reshape(-1)
        solid = self.image[:, 6] > 0
        self.seen = solid.copy()
        self.seen[:-self.width - 1] |= solid[self.width + 1:]
        self.low = np.asarray(low, np.float32)
        self.high = self.low + np.array([self.width, self.height]) / detail
        self.detail = detail


def wide_blur(image: np.ndarray, radius: float) -> np.ndarray:
    return soft_blur(image, max(1, round(radius)))


class Parts:
    def __init__(self):
        self.items = []

    def add(self, position, color, shine, kind: int, alpha=1.0) -> None:
        position = np.asarray(position, np.float32)
        shape = position.shape[:-1]
        layer = np.empty((*shape, 7), np.float32)
        opacity = np.broadcast_to(np.asarray(alpha, np.float32), shape)
        layer[..., :3] = np.broadcast_to(color, (*shape, 3)) * opacity[..., None]
        layer[..., 3:6] = np.broadcast_to(shine, (*shape, 3))
        layer[..., 6] = opacity
        self.items.append((position.reshape(-1, 3), layer.reshape(-1, 7), np.full(position.size // 3, kind, np.uint8)))

    def sprite(self, detail: float, shadow: float = 0.0, fold: float = 0.0) -> Sprite:
        bounds = np.stack([edge for position, _, _ in self.items for edge in (position[:, :2].min(axis=0), position[:, :2].max(axis=0))])
        pad = 4.0 + 12.0 * (shadow > 0)
        low = np.floor(bounds.min(axis=0) - pad)
        size = np.ceil((bounds.max(axis=0) + pad - low) * detail).astype(np.int64)
        fine = size * SUPERSAMPLE
        image = np.zeros((fine[0] * fine[1], 7), np.float32)
        kinds = np.zeros(fine[0] * fine[1], np.uint8)
        height = np.full(fine[0] * fine[1], -np.inf, np.float32)
        top = np.empty(fine[0] * fine[1], np.int64)
        for position, layer, kind in self.items:
            cell = ((position[:, :2] - low) * detail * SUPERSAMPLE).astype(np.int64)
            flat = cell[:, 1] * fine[0] + cell[:, 0]
            order = np.argsort(position[:, 2], kind="stable")
            top[flat[order]] = order
            chosen = order[(top[flat[order]] == order) & (position[order, 2] >= height[flat[order]])]
            target = flat[chosen]
            image[target], kinds[target], height[target] = layer[chosen], kind[chosen], position[chosen, 2]
        if fold:
            filled = np.flatnonzero(np.isfinite(height))
            self._shade_folds(image, filled, height[filled], fine, detail * SUPERSAMPLE, fold)
        image = image.reshape(size[1], SUPERSAMPLE, size[0], SUPERSAMPLE, 7).mean(axis=(1, 3))
        kinds = kinds.reshape(size[1], SUPERSAMPLE, size[0], SUPERSAMPLE).max(axis=(1, 3))
        if shadow:
            dark = wide_blur(image[..., 6], 3.6 * detail) * shadow
            image[..., 6] += (1 - image[..., 6]) * dark
        return Sprite(image, kinds, low, detail)

    @staticmethod
    def _shade_folds(image, filled, height, fine, scale: float, strength: float) -> None:
        depth = np.zeros((fine[1], fine[0], 2), np.float32)
        base = height.min()
        depth.reshape(-1, 2)[filled] = np.stack([height - base, np.ones_like(height)], -1)
        dark = np.zeros(len(filled), np.float32)
        for radius, reach, weight in ((0.9, 5.0, 0.60), (3.2, 12.0, 0.65)):
            soft = wide_blur(depth, radius * scale).reshape(-1, 2)[filled]
            above = soft[:, 0] / np.maximum(soft[:, 1], 1e-3) - (height - base)
            dark += weight * np.clip(above / reach, 0, 1)
        dark = np.clip(dark, 0, 1)[:, None] * strength
        image[filled, :3] *= 1 - dark * np.array([0.72, 1.0, 0.94], np.float32)
        image[filled, 3:6] *= 1 - 0.8 * dark


def facing(x: float, y: float, spin: float) -> np.ndarray:
    normal = unit((x, y, 1.0))
    side = unit(np.cross((0.0, 1.0, 0.0), normal))
    up = np.cross(normal, side)
    c, s = math.cos(spin), math.sin(spin)
    turn = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]], np.float32)
    return turn @ np.stack([side, up, normal]).astype(np.float32)


def peony_petal(u, v, layer: float, around: float, wave, size: float) -> np.ndarray:
    inner = 1.0 - layer
    top = 12 + 84 * layer ** 1.25 + (7 + 7 * layer) * math.sin(wave[0])
    bottom = min(160.0, top + 62 + 40 * layer)
    ripple = np.sin(5.2 * v + wave[1]) + 0.65 * np.sin(11.5 * v + wave[2]) + 0.35 * np.sin(21 * v + wave[3])
    tip = math.radians(top) + (0.16 + 0.34 * layer) * np.abs(v) ** 3.2 + PETAL_RUFFLE * (0.6 + 0.6 * layer) * ripple
    polar = math.radians(bottom) + (tip - math.radians(bottom)) * u
    half = math.radians(64 * inner + 48 * layer) * (0.62 + 0.38 * smoothstep(0.0, 0.7, u))
    angle = around + half * v + 0.10 * np.sin(3 * u + wave[4])
    radius = 0.20 + 0.68 * layer
    flare = 1 + 0.07 * v + 0.24 * layer ** 2 * u ** 5 + (0.018 + 0.035 * layer) * ripple * u ** 4
    reach = radius * flare * size
    ring = reach * np.sin(polar)
    return np.stack([ring * np.cos(angle), ring * np.sin(angle), 0.92 * reach * np.cos(polar)], -1).astype(np.float32)


def petal_color(u, v, light, warm, wave) -> np.ndarray:
    color = mix(tone(PETAL_DEEP), tone(PETAL_BODY), smoothstep(0.0, 0.62, u))
    color = mix(color, tone(PETAL_PALE), 0.62 * smoothstep(0.60, 1.0, u))
    vein = np.exp(-(np.sin(math.pi * (4.5 * v + 0.5 * np.sin(3 * u + wave[1]) * v)) / 0.20) ** 2)
    color = mix(color, tone(PETAL_VEIN), 0.20 * vein * smoothstep(0.2, 0.5, u) * smoothstep(1.0, 0.8, u))
    color = mix(color, tone(PETAL_WARM), warm)
    light = np.clip(light, 0, 1.2)
    return color * (0.44 + 0.66 * light)[..., None] * mix(np.array([1.0, 0.86, 0.94]), np.ones(3), light)


def build_peony(number: int, detail: float) -> Sprite:
    _, _, size, tilt_x, tilt_y, spin, _ = FLOWERS[number]
    rng = np.random.default_rng((SEED, 10, number))
    matrix = facing(tilt_x, tilt_y, spin)
    toward = unit(LIGHT[:2])
    parts = Parts()
    for level, (layer, count) in enumerate(PETAL_LAYERS):
        radius = size * (0.24 + 0.80 * layer)
        rows, columns = (max(30, round(side * radius * detail * SUPERSAMPLE)) for side in (1.40 + 0.25 * layer, 1.85))
        u, v = np.meshgrid(np.linspace(0.26 * (1 - layer), 1, rows, dtype=np.float32), np.linspace(-1, 1, columns, dtype=np.float32), indexing="ij")
        for petal in range(count):
            wave = rng.uniform(0, TAU, 5)
            around = TAU * (petal + 0.5 * (level % 2)) / count + rng.normal(0, 0.12) + 0.7 * level
            place = peony_petal(u, v, layer, around, wave, size * rng.uniform(0.96 - 0.06 * layer, 1.05 + 0.04 * layer)) @ matrix
            normal = surface_normals(place)
            lean = (place[..., 0] * toward[0] + place[..., 1] * toward[1]) / size
            light = 0.40 + 0.34 * lean + 0.42 * np.clip(normal @ unit(LIGHT), 0, 1) - 0.12 * (1 - u)
            warm = 0.50 * (1 - layer) ** 2 * smoothstep(1.0, 0.45, u)
            edge = np.maximum(smoothstep(0.945, 0.985, u), smoothstep(0.94, 0.99, np.abs(v)) * smoothstep(0.5, 0.8, u))
            color = petal_color(u, v, light, warm, wave)
            color = mix(color, tone(PETAL_PALE) * (0.62 + 0.4 * np.clip(light, 0, 1))[..., None], 0.55 * edge)
            lit = smoothstep(0.0, 0.95, lean + 0.12)
            shine = tone(RIM_PALE) * ((0.10 + 0.85 * lit) * edge)[..., None]
            shine = shine + tone(RIM_WARM) * (0.22 * lit ** 1.5 * smoothstep(0.45, 1.0, u))[..., None]
            parts.add(place, color, shine, PETAL_M)
    return parts.sprite(detail, shadow=0.55, fold=FOLD_SHADOW)


def polyline(points, a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    length = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))])
    corners = length / length[-1]
    return np.stack([np.interp(a, corners, points[:, 0]), np.interp(a, corners, points[:, 1])], -1), corners


def build_paper(spec, rng: np.random.Generator, detail: float) -> Sprite:
    outline, shade, pale, opacity, bright = spec
    points = np.asarray(outline, np.float32) - np.asarray(KNOT, np.float32)
    span = float(np.linalg.norm(np.diff(points, axis=0), axis=1).sum())
    far = float(np.linalg.norm(points, axis=1).max())
    rows, columns = (round(side * detail * SUPERSAMPLE * 1.08) for side in (far, span))
    t, a = np.meshgrid(np.linspace(0.02, 1, rows, dtype=np.float32), np.linspace(0, 1, columns, dtype=np.float32), indexing="ij")
    rim, corners = polyline(points, a[0])
    place = rim[None] * t[..., None]
    swell = 5.0 * np.sin(math.pi * t) * np.sin(TAU * 1.5 * a + rng.uniform(0, TAU))
    place = place + swell[..., None] * np.array([0.3, 0.1])
    facet = np.clip(np.searchsorted(corners, a[0], side="right") - 1, 0, len(corners) - 2)
    lean = (place @ unit(LIGHT[:2])) / far
    level = bright + rng.uniform(-0.17, 0.17, len(corners))[facet][None] + 0.26 * lean
    wash = np.sin(7 * a + 3.1 * t + rng.uniform(0, TAU)) + np.sin(15 * a - 4.3 * t + rng.uniform(0, TAU))
    level = level + 0.15 * smoothstep(0.3, 0.6, wash) - 0.14 * smoothstep(-0.3, -0.7, wash)
    line, glint = np.zeros_like(t), np.zeros_like(t)
    width = 0.95 / span
    for spot in corners[1:-1]:
        line += 0.8 * np.exp(-((a - spot) * t / width) ** 2)
        level += 0.16 * np.exp(-np.maximum(a - spot, 0) / 0.05) * (a > spot) * t
    for _ in range(PAPER_CREASES):
        spot, bend, begin = rng.uniform(0.05, 0.95), rng.normal(0, 0.10), rng.uniform(0.0, 0.35)
        offset = (a - spot - bend * (1 - t) ** 2) * np.maximum(t, 0.1)
        fade = smoothstep(begin + 0.6, begin + 0.25, t)
        line += 0.7 * fade * np.exp(-(offset / width) ** 2)
        glint += fade * np.exp(-((offset - 3.2 * width) / (2.2 * width)) ** 2)
        level += 0.12 * fade * np.exp(-np.maximum(offset, 0) / 0.04) * (offset > 0)
    cross = t - 0.62 - 0.35 * (a - 0.5)
    level += 0.10 * smoothstep(-0.004, 0.004, cross)
    glint += 0.45 * np.exp(-(cross / (1.4 / far)) ** 2)
    border = np.exp(-((1 - t) * far / 1.9) ** 2) + np.exp(-(np.minimum(a, 1 - a) * span * np.maximum(t, 0.2) / 1.6) ** 2)
    border = np.minimum(border, 1)
    level = np.clip(level, 0, 1)
    color = mix(tone(shade) * 0.72, tone(pale), level)
    color = mix(color, tone(PAPER_WARM) * (0.55 + 0.4 * level)[..., None], 0.55 * smoothstep(0.42, 0.05, t))
    color = mix(color, tone(PAPER_LINE), 0.75 * np.minimum(line, 1))
    lit = np.clip(0.30 + 0.9 * lean, 0, 1) * bright
    shine = tone(RIM_PALE) * ((0.16 + 0.95 * lit) * border + 0.30 * lit * np.minimum(glint, 1))[..., None]
    shine = shine + tone(RIM_WARM) * (0.30 * lit ** 2 * smoothstep(0.5, 1.0, t) * smoothstep(0.35, 0.8, level))[..., None]
    alpha = np.clip(opacity * (0.90 + 0.12 * level) + 0.2 * border, 0, 0.96)
    parts = Parts()
    parts.add(np.concatenate([place, np.zeros((*t.shape, 1), np.float32)], -1), color, shine, PAPER_M, alpha)
    return parts.sprite(detail)


def add_strip(parts: Parts, line, width, depth: float, dark, light, shine, kind: int, rows: int) -> None:
    side = sideways(line)
    v = np.linspace(-1, 1, rows, dtype=np.float32)
    flat = line[:, None] + side[:, None] * (width[:, None] * v)[..., None]
    toward = side @ unit(LIGHT[:2])
    lit = np.clip(0.42 + 0.55 * toward[:, None] * v, 0, 1) * np.sqrt(np.clip(1 - 0.75 * v ** 2, 0, 1))
    glint = smoothstep(0.50, 0.9, toward[:, None] * v) * np.asarray(shine)[:, None]
    place = np.concatenate([flat, np.full((*flat.shape[:2], 1), depth)], -1)
    parts.add(place, mix(tone(dark), tone(light), lit), tone(RIM_WARM) * glint[..., None], kind)


def build_stems(stems, detail: float) -> Sprite:
    parts = Parts()
    for number, (start, control, end, width) in enumerate(stems):
        start, control, end = (np.subtract(point, KNOT) for point in (start, control, end))
        t = np.linspace(0, 1, round(4 * detail * math.dist(start, end)))
        line = bezier(start, control, end, t)
        knots = np.exp(-((t - 0.60 - 0.06 * (number % 4)) / 0.02) ** 2)
        add_strip(parts, line, width * (1 - 0.2 * t) * (1 + 0.22 * knots), -0.2 * number, STEM_DARK, STEM_LIGHT,
                  0.30 * t, STEM_M, round(6 * width * detail))
        if stems is LOWER_STEMS:
            turn = np.linspace(0, TAU, 60)[:, None] * np.ones(12)
            disc = np.stack([np.cos(turn), 0.5 * np.sin(turn), 0 * turn], -1) * np.linspace(0, 0.8 * width, 12)[:, None]
            parts.add(disc + (*end, 1), tone(STEM_LIGHT) * 1.1, tone(RIM_WARM) * 0.1, STEM_M)
    return parts.sprite(detail, shadow=0.35)


def build_leaf(spec, detail: float) -> Sprite:
    start, control, end, width = spec
    length = 1.2 * math.dist(start, end)
    t = np.linspace(0, 1, round(3 * detail * length))
    v = np.linspace(-1, 1, round(6 * detail * width))
    line = bezier(start, control, end, t) - np.asarray(start, np.float32)
    side = sideways(line)
    shape = width * np.sin(math.pi * t ** 0.8) ** 0.85 * (1 - 0.30 * t)
    flat = line[:, None] + side[:, None] * (shape[:, None] * v)[..., None]
    branching = np.sin(math.pi * (7 * t[:, None] - 2.0 * np.abs(v)))
    vein = np.exp(-(v / 0.07) ** 2) + 0.35 * np.exp(-(branching / 0.2) ** 2)
    half = np.sign(v) * (side @ unit(LIGHT[:2]))[:, None]
    lit = np.clip(0.34 + 0.34 * half + 0.26 * vein, 0, 1)
    edge = smoothstep(0.86, 0.97, np.abs(v)) * smoothstep(0.1, 0.5, t)[:, None]
    parts = Parts()
    place = np.concatenate([flat, np.zeros((*flat.shape[:2], 1))], -1)
    parts.add(place, mix(tone(LEAF_DARK), tone(LEAF_LIGHT), lit), tone(RIM_WARM) * (0.22 * edge)[..., None], LEAF_M)
    return parts.sprite(detail, shadow=0.45)


def add_blossom(parts: Parts, center, size: float, matrix, dark, light, shine: float, rng, detail: float, petals: int = 4) -> None:
    count = max(10, round(3.4 * size * detail))
    u, v = np.meshgrid(np.linspace(0.05, 1, count, dtype=np.float32), np.linspace(-1, 1, count, dtype=np.float32), indexing="ij")
    begin = rng.uniform(0, TAU)
    for number in range(petals):
        angle = begin + TAU * number / petals + rng.normal(0, 0.1)
        wide = 0.60 * u ** 0.8 * np.sqrt(np.clip(1.06 - u ** 3, 0, 1))
        along, across = u * (1 - 0.10 * v ** 2), v * wide * 4.4 / petals
        local = np.stack([along * math.cos(angle) - across * math.sin(angle), along * math.sin(angle) + across * math.cos(angle),
                          0.40 * u ** 1.6 + 0.12 * v ** 2 + 0.02 * number], -1)
        place = local.astype(np.float32) @ matrix * np.float32(size)
        lit = np.clip(0.08 + 0.38 * u + 0.40 * (surface_normals(place) @ unit(LIGHT)), 0, 1)
        edge = np.maximum(smoothstep(0.86, 0.97, u), smoothstep(0.86, 0.97, np.abs(v)) * smoothstep(0.4, 0.7, u))
        toward = smoothstep(-0.2, 0.9, (place[..., :2] @ unit(LIGHT[:2])) / size)
        parts.add(place + np.asarray(center, np.float32), mix(tone(dark), tone(light), lit),
                  tone(RIM_PALE) * (shine * (0.25 + toward) * edge)[..., None], FILLER_M)


def build_filler(spec, number: int, detail: float) -> Sprite:
    rng = np.random.default_rng((SEED, 20, number))
    parts = Parts()
    matrix = facing(rng.normal(0, 0.35), rng.normal(-0.1, 0.3), 0)
    add_blossom(parts, (0, 0, 0), spec[2], matrix, FILLER_DARK, FILLER_LIGHT, 0.30, rng, detail)
    turn = np.linspace(0, TAU, 40)[:, None]
    disc = np.stack([np.cos(turn), np.sin(turn), np.ones_like(turn)], -1) * np.linspace(0, 1, 12)[None, :, None]
    parts.add(disc * (0.15 * spec[2], 0.15 * spec[2], 0) + (0, 0, 8), tone(PETAL_WARM) * 0.8, 0.0, FILLER_M)
    return parts.sprite(detail, shadow=0.45, fold=0.4)


def build_sprig(spec, number: int, detail: float) -> Sprite:
    start, end, twigs, size, pink = spec
    rng = np.random.default_rng((SEED, 30, number))
    parts = Parts()
    end = np.subtract(end, start).astype(np.float32)
    length = float(np.linalg.norm(end))
    normal = np.array([-end[1], end[0]]) / length
    main = bezier((0, 0), 0.5 * end + normal * rng.normal(0, 0.12) * length, end, np.linspace(0, 1, round(4 * detail * length)))
    add_strip(parts, main, np.linspace(1.5, 0.8, len(main)), 0, TWIG_DARK, TWIG_LIGHT, np.full(len(main), 0.3), STEM_M, 12)
    tips = [main[-1]]
    for twig in range(twigs):
        share = 0.38 + 0.58 * (twig + rng.random()) / twigs
        base = main[round(share * (len(main) - 1))]
        side = 1 if twig % 2 else -1
        heading = math.atan2(end[1], end[0]) + side * rng.uniform(0.35, 0.95)
        reach = length * rng.uniform(0.20, 0.42) * (1.2 - 0.5 * share)
        tip = base + reach * np.array([math.cos(heading), math.sin(heading)])
        line = bezier(base, (base + tip) / 2 + 0.12 * reach * end / length, tip, np.linspace(0, 1, round(4 * detail * reach) + 8))
        add_strip(parts, line, np.linspace(0.95, 0.6, len(line)), -0.1, TWIG_DARK, TWIG_LIGHT, np.full(len(line), 0.3), STEM_M, 8)
        tips.append(tip)
        if size < 6:
            tips.append(line[len(line) // 2] + side * 0.16 * reach * normal)
    for tip in tips:
        own = size * rng.uniform(0.75, 1.25)
        matrix = facing(rng.normal(0, 0.5), rng.normal(0, 0.5), 0)
        dark, light = (PETAL_VEIN, BUD_PINK) if pink else (BUD_PINK, BUD_PALE)
        add_blossom(parts, (*tip, 4.0 + rng.random()), own, matrix, dark, light, 0.75 if pink else 1.0, rng, max(detail, 1.0), 4 + pink)
    return parts.sprite(detail)


def add_ribbon(parts: Parts, spine, side, width, depth, shade, rng: np.random.Generator, rows: int, forked: bool = False) -> None:
    v = np.linspace(-1, 1, rows, dtype=np.float32)
    flat = spine[:, None] + side[:, None] * (width[:, None] * v)[..., None]
    silk = 0.5 + 0.5 * np.sin(TAU * 1.6 * v + rng.uniform(0, TAU))
    edge = smoothstep(0.80, 0.94, np.abs(v))
    shade = np.clip(shade, 0, 1)[:, None]
    lit = np.clip(shade * (0.72 + 0.36 * silk), 0, 1)
    color = mix(tone(RIBBON_DARK) * 0.8, tone(RIBBON_BODY), smoothstep(0.05, 0.50, lit))
    color = mix(color, tone(RIBBON_LIGHT), smoothstep(0.45, 1.0, lit))
    shine = tone(RIBBON_SHINE) * ((0.08 + 0.34 * shade) * edge + 0.42 * shade ** 4 * silk)[..., None]
    height = np.broadcast_to(np.asarray(depth, np.float32).reshape(-1, 1, 1), (*flat.shape[:2], 1))
    place = np.concatenate([flat, height], -1)
    if forked:
        along = np.linspace(0, 1, len(spine))[:, None]
        keep = along < 0.99 - 0.035 * (1 + v)
        place, color, shine = place[keep], color[keep], shine[keep]
    parts.add(place, color, shine, RIBBON_M)


def build_bow(rng: np.random.Generator, detail: float) -> Sprite:
    parts = Parts()
    s = np.linspace(0, 1, round(900 * detail))
    rows = round(90 * detail)
    for points, width, axis, offset in BOW_RINGS:
        side = np.broadcast_to(unit(axis), (len(s), 2))
        size = width * (0.40 + 0.60 * np.sin(math.pi * s) ** 0.6)
        front = smoothstep(0.42, 0.58, s)
        shade = 0.40 + 0.52 * np.sin(math.pi * (1.7 * s + 0.1)) ** 2 - 0.22 * front + 0.12 * np.sin(9 * s + offset)
        shade = shade * smoothstep(0.0, 0.16, np.minimum(s, 1 - s) + 0.03)
        add_ribbon(parts, curve(points, s), side, size, 1.0 + 1.5 * (1 - front), shade, rng, rows)
    knot = np.stack([2.0 * np.sin(5 * s), -10 + 21 * s], -1)
    across = np.stack([np.ones_like(s), np.full_like(s, 0.18)], -1)
    bulge = np.sin(math.pi * s)
    add_ribbon(parts, knot, across, 10.0 - 2.4 * bulge, 5.0, 0.28 + 0.60 * bulge ** 2, rng, rows)
    return parts.sprite(detail, shadow=0.45)


def build_tail(points, width: float, rng: np.random.Generator, detail: float) -> Sprite:
    parts = Parts()
    s = np.linspace(0, 1, round(1500 * detail))
    spine = curve(points, s)
    twist = np.cos(TAU * 1.15 * s + 0.6)
    size = width * (0.70 + 0.30 * twist) * smoothstep(-0.12, 0.2, s)
    shade = 0.24 + 0.66 * (0.5 + 0.5 * np.cos(TAU * 1.15 * s + 3.4)) ** 1.5 + 0.10 * s
    add_ribbon(parts, spine, sideways(spine), size, 0.0, shade, rng, round(70 * detail), forked=True)
    return parts.sprite(detail, shadow=0.35)


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.shift = np.array([width / 2, height / 2], np.float32) - np.array(CAMERA_CENTER, np.float32) * self.k
        self.detail = self.k * SPRITE_DETAIL
        self.peonies = [build_peony(number, self.detail) for number in range(len(FLOWERS))]
        self.places = np.array([self._posed(spec[:2]) for spec in FLOWERS])
        papers = (*PAPER_BACK, *PAPER_FRONT, PAPER_SKIRT, PAPER_APRON)
        papers = [build_paper(spec, np.random.default_rng((SEED, 40, i)), self.detail) for i, spec in enumerate(papers)]
        self.back, self.front = papers[:len(PAPER_BACK)], papers[len(PAPER_BACK):-2]
        self.skirt, self.apron = papers[-2:]
        self.stems, self.lower_stems = (build_stems(stems, self.detail) for stems in (STEMS, LOWER_STEMS))
        self.leaves = [build_leaf(spec, self.detail) for spec in LEAVES]
        self.fillers = [build_filler(spec, i, self.detail) for i, spec in enumerate(FILLERS)]
        self.sprigs = [build_sprig(spec, i, self.detail) for i, spec in enumerate(SPRIGS)]
        rng = np.random.default_rng((SEED, 50))
        self.bow = build_bow(rng, self.detail)
        self.tails = [build_tail(points, size, rng, self.detail) for points, size, _ in TAILS]
        self._build_sparkles(np.random.default_rng((SEED, 52)))
        self._build_dust(np.random.default_rng((SEED, 53)))

    @staticmethod
    def _posed(place) -> np.ndarray:
        c, s = math.cos(BOUQUET_TILT), math.sin(BOUQUET_TILT)
        away = np.subtract(place, CAMERA_CENTER)
        return away @ np.array([[c, s], [-s, c]]) + CAMERA_CENTER + BOUQUET_SHIFT

    def _build_sparkles(self, rng: np.random.Generator) -> None:
        count = SPARKLES + AIR_SPARKLES
        self.sparkle_flower = np.arange(count) % len(FLOWERS)
        angle = rng.uniform(0, TAU, count)
        far = np.concatenate([rng.uniform(0.35, 1.1, SPARKLES), rng.uniform(1.4, 3.6, AIR_SPARKLES)])
        size = np.array([FLOWERS[i][2] for i in self.sparkle_flower])
        self.sparkle_offset = np.stack([np.cos(angle) * far * size, np.sin(angle) * far * size], -1)
        self.sparkle_light = (0.5 + 0.5 * np.cos(TAU * rng.random(count))) ** SPARKLE_SHARPNESS
        self.sparkle_reach = SPARKLE_REACH[0] + (SPARKLE_REACH[1] - SPARKLE_REACH[0]) * rng.random(count) ** 1.8

    def _build_dust(self, rng: np.random.Generator) -> None:
        near = rng.random(DUST_COUNT) < 0.5
        around = rng.normal(0, 1, (DUST_COUNT, 2)) * (190, 170) + (400, 520)
        anywhere = CAMERA_CENTER + rng.uniform(-1, 1, (DUST_COUNT, 2)) * np.array([0.5, 0.89]) * FRAME_WIDTH * VIEW_WIDTH
        self.dust = np.where(near[:, None], around, anywhere)
        self.dust_size = DUST_SIZE[0] + (DUST_SIZE[1] - DUST_SIZE[0]) * rng.random(DUST_COUNT) ** 3.5
        dim = np.sin(math.pi * rng.random(DUST_COUNT)) ** 1.5 * rng.uniform(0.45, 1.0, DUST_COUNT)
        self.dust_light = dim * rng.uniform(0.35, 1.0, DUST_COUNT)
        self.dust_color = np.stack([tone(c) for c in DUST_COLORS])[rng.integers(0, 3, DUST_COUNT)]

    def stamp(self, sprite: Sprite, place, angle: float = 0.0, bend=None, sheen: float = 0.0,
              fade: float = 1.0, posed: bool = True) -> None:
        corners = np.array([[x, y] for x in (sprite.low[0], sprite.high[0]) for y in (sprite.low[1], sprite.high[1])])
        if posed:
            place, angle = self._posed(place), angle + BOUQUET_TILT
        c, s = math.cos(angle), math.sin(angle)
        turned = np.stack([c * corners[:, 0] - s * corners[:, 1], s * corners[:, 0] + c * corners[:, 1]], -1)
        slack = np.array([2.2 * RIBBON_WAVE if bend else 1.0, 1.0])
        origin = np.asarray(place, np.float32) * self.k + self.shift
        low = np.floor(origin + (turned.min(axis=0) - slack) * self.k).astype(np.int64)
        high = np.ceil(origin + (turned.max(axis=0) + slack) * self.k).astype(np.int64)
        left, top = max(0, low[0]), max(0, low[1])
        right, bottom = min(self.width, high[0]), min(self.height, high[1])
        if left >= right or top >= bottom:
            return
        x = ((np.arange(left, right) + 0.5 - origin[0]) / self.k).astype(np.float32)[None]
        y = ((np.arange(top, bottom) + 0.5 - origin[1]) / self.k).astype(np.float32)[:, None]
        sx, sy = c * x + s * y, -s * x + c * y
        if bend:
            sx = sx - bend(sy)
        sx, sy = (sx - sprite.low[0]) * sprite.detail - 0.5, (sy - sprite.low[1]) * sprite.detail - 0.5
        inside = np.flatnonzero((sx >= 0) & (sy >= 0) & (sx < sprite.width - 1) & (sy < sprite.height - 1))
        sx, sy = sx.ravel()[inside], sy.ravel()[inside]
        ix, iy = sx.astype(np.int64), sy.astype(np.int64)
        base = iy * sprite.width + ix
        image = sprite.image
        seen = sprite.seen.take(base)
        base, inside = base[seen], inside[seen]
        fx, fy = (sx - ix)[seen, None].astype(np.float32), (sy - iy)[seen, None].astype(np.float32)
        value = image.take(base, axis=0)
        value += (image.take(base + 1, axis=0) - value) * fx
        lower = image.take(base + sprite.width, axis=0)
        lower += (image.take(base + sprite.width + 1, axis=0) - lower) * fx
        lower -= value
        lower *= fy
        value += lower
        if fade != 1:
            value *= np.float32(fade)
        columns = right - left
        row, col = inside // columns + top, inside % columns + left
        target = row * self.width + col
        ripple = np.sin(sheen + (0.9 * col + 1.6 * row) / (self.k * 84.0)).astype(np.float32)
        shimmer = 1 + SHEEN_DEPTH * ripple
        result = self.image.take(target, axis=0)
        result *= 1 - value[:, 6:]
        result += value[:, :3]
        result += value[:, 3:6] * shimmer[:, None]
        self.image[target] = result
        kind = sprite.kind[base + (fx[:, 0] > 0.5) + sprite.width * (fy[:, 0] > 0.5)]
        shown = (fade > 0.4) & (kind > 0)
        self.kind[target[shown]] = kind[shown]

    def render(self) -> tuple[np.ndarray, np.ndarray]:
        self.image = np.zeros((self.width * self.height, 3), np.float32)
        self.kind = np.zeros(self.width * self.height, np.uint8)
        self._dust()
        self._petals(BACK_PETALS)
        self._paper(self.back)
        self.stamp(self.skirt, KNOT, sheen=SHEEN)
        self.stamp(self.lower_stems, KNOT, sheen=SHEEN)
        self.stamp(self.apron, KNOT, sheen=SHEEN)
        for sprig, spec, tilt in zip(self.sprigs, SPRIGS, SPRIG_TILTS):
            self.stamp(sprig, spec[0], tilt, sheen=SHEEN)
        self.stamp(self.stems, KNOT, sheen=SHEEN)
        for leaf, spec, tilt in zip(self.leaves, LEAVES, LEAF_TILTS):
            self.stamp(leaf, spec[0], tilt, sheen=SHEEN)
        for filler, (x, y, _, tilt) in zip(self.fillers, FILLERS):
            self.stamp(filler, (x, y), tilt, sheen=SHEEN)
        for peony, (x, y, *_, tilt) in zip(self.peonies, FLOWERS):
            self.stamp(peony, (x, y), tilt, sheen=SHEEN)
        self._paper(self.front)
        self._ribbon()
        self._sparkle()
        self._petals(FRONT_PETALS)
        return self.image.reshape(self.height, self.width, 3), self.kind.reshape(self.height, self.width)

    def _paper(self, papers) -> None:
        for i, paper in enumerate(papers):
            self.stamp(paper, KNOT, sheen=SHEEN - i)

    def _ribbon(self) -> None:
        for tail, (points, _, (first, second)) in zip(self.tails, TAILS):
            reach = 1.03 * points[-1][1]

            def wave(y, reach=reach, first=first, second=second):
                share = np.maximum(y, 0) / reach
                swing = np.sin(first - 3.0 * share) + 0.35 * np.sin(second - 6 * share)
                return RIBBON_WAVE * share ** 1.4 * swing
            self.stamp(tail, KNOT, bend=wave, sheen=SHEEN)
        self.stamp(self.bow, KNOT, BOW_TILT, sheen=SHEEN)

    def _sparkle(self) -> None:
        spots = (self.places[self.sparkle_flower] + self.sparkle_offset) * self.k + self.shift
        for (x, y), light, size in zip(spots, self.sparkle_light, self.sparkle_reach):
            if light < 0.03:
                continue
            arm = size * self.k * (0.45 + 0.55 * light)
            reach = math.ceil(1.5 * arm)
            left, right = max(0, int(x) - reach), min(self.width, int(x) + reach + 1)
            top, bottom = max(0, int(y) - reach), min(self.height, int(y) + reach + 1)
            if left >= right or top >= bottom:
                continue
            dx = np.abs(np.arange(left, right) + 0.5 - x)[None]
            dy = np.abs(np.arange(top, bottom) + 0.5 - y)[:, None]
            thin = max(0.6, SPARKLE_WIDTH * self.k)
            star = np.exp(-(dy / thin) ** 2 - (dx / (0.55 * arm)) ** 2) + np.exp(-(dx / thin) ** 2 - (dy / (0.55 * arm)) ** 2)
            star += 0.8 * np.exp(-(dx ** 2 + dy ** 2) / (2.8 * self.k) ** 2)
            star = (SPARKLE_LIGHT * light * star).ravel().astype(np.float32)
            target = (np.arange(top, bottom)[:, None] * self.width + np.arange(left, right)).ravel()
            self.image[target] += star[:, None] * tone(SPARKLE_COLOR)
            self.kind[target[star > 0.35]] = SPARK_M

    def _dust(self) -> None:
        place = self.dust * self.k + self.shift
        spread = np.maximum(0.75, self.dust_size * self.k * 0.62)
        for (x, y), amount, radius, color in zip(place, self.dust_light, spread, self.dust_color):
            reach = math.ceil(3 * radius)
            left, right = max(0, int(x) - reach), min(self.width, int(x) + reach + 1)
            top, bottom = max(0, int(y) - reach), min(self.height, int(y) + reach + 1)
            if left >= right or top >= bottom or amount < 0.02:
                continue
            gx = np.exp(-((np.arange(left, right) + 0.5 - x) / radius) ** 2)
            gy = np.exp(-((np.arange(top, bottom) + 0.5 - y) / radius) ** 2)
            spot = (1.9 * amount * gy[:, None] * gx).ravel().astype(np.float32)
            target = (np.arange(top, bottom)[:, None] * self.width + np.arange(left, right)).ravel()
            self.image[target] += spot[:, None] * color
            self.kind[target[spot > 0.08]] = SPARK_M

    def _petals(self, petals) -> None:
        for number, (spot, size, pose, light, fade) in enumerate(petals):
            place, reach = np.asarray(spot) * self.k + self.shift, 1.2 * size * self.k
            if np.any(place < -reach) or np.any(place > np.array([self.width, self.height]) + reach):
                continue
            wave = np.random.default_rng((SEED, 51, len(petals), number)).uniform(0, TAU, 3)
            count = max(16, round(3.4 * size * self.k))
            u, v = np.meshgrid(np.linspace(0.02, 1, count, dtype=np.float32), np.linspace(-1, 1, count, dtype=np.float32), indexing="ij")
            wide = 0.62 * u ** 0.62 * np.sqrt(np.clip(1.01 - u ** 5, 0, 1)) * PETAL_SLIM
            ripple = np.sin(5 * v + wave[0]) + 0.6 * np.sin(11 * v + wave[1])
            local = np.stack([u * (1 - 0.08 * v ** 2) + 0.018 * ripple * u ** 6 - 0.55, v * wide,
                              0.42 * u ** 1.8 + 0.26 * v ** 2 * u + 0.02 * ripple * u ** 3 - 0.15], -1)
            place = local @ facing(*pose) * np.float32(size)
            level = light * (0.40 + 0.72 * np.clip(surface_normals(place) @ unit(LIGHT), 0, 1)) + 0.12 * u
            edge = np.maximum(smoothstep(0.93, 0.985, u), smoothstep(0.91, 0.98, np.abs(v)) * smoothstep(0.2, 0.5, u))
            color = petal_color(0.30 + 0.70 * u, v, level, 0.0, wave)
            shine = tone(RIM_PALE) * (light * (0.14 * u ** 2 + 0.50 * edge))[..., None]
            parts = Parts()
            parts.add(place, color, shine, PETAL_M)
            self.stamp(parts.sprite(self.k), spot, fade=fade, posed=False)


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
        self.chars = sorted(set(" " + "".join(WORDS.values()) + PAPER_STROKES + EDGE_CHARS))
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
        x = (col + 0.5) * self.scene.width / self.cols / self.scene.k - self.scene.shift[0] / self.scene.k - KNOT[0]
        y = (row + 0.5) * self.scene.height / self.rows / self.scene.k - self.scene.shift[1] / self.scene.k - KNOT[1] - 6
        slope = x / np.where(np.abs(y) < 1, 1, y)
        strokes = np.array([self.chars.index(char) for char in PAPER_STROKES])
        self.letters[PAPER_M] = strokes[np.where(slope > 0.35, 0, np.where(slope < -0.35, 2, 1))]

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
        glow = np.maximum(glow * np.array(BLOOM_TINT, np.float32) * GLOW_INTENSITY - 0.003, 0)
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
                 (f"bloom 100%   petals {len(BACK_PETALS) + len(FRONT_PETALS)}", HUD_DIM),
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
