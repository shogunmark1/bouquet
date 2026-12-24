"""Animated ASCII tulip bouquet, built on top of tulip_bouquet.py.

The still version renders a single instant. Here every part of that instant is
driven by a seamless time loop:

  * tulips slowly breathe from bud to full bloom (staggered across the bouquet)
  * stems, leaves, blossoms and heads sway together in a gentle gusting breeze
  * the whole bouquet rocks subtly as the light drifts across it
  * loose petals spiral down continuously, fading in at the top and out below
  * sun shafts shimmer and dust motes rise and twinkle

Run interactively:
    python tulip_bouquet_animated.py

Export a looping GIF (no Pillow / ffmpeg needed):
    python tulip_bouquet_animated.py --gif tulip_bouquet.gif

All animation frequencies are integer multiples of 2*pi / duration, so the last
frame joins smoothly back onto the first.
"""

from __future__ import annotations

import argparse
import math
import os
import struct
import sys
import time
from pathlib import Path

import numpy as np
import pygame

import tulip_bouquet as tb


TAU = tb.TAU


class AnimatedBouquet(tb.Bouquet):
    """Bouquet with breathing blooms and a coherent, height-based sway."""

    def __init__(self, spacing: float, duration: float):
        super().__init__(spacing)
        self.duration = duration
        rng = np.random.default_rng(tb.SEED + 17)

        # A continuous bend across each stem/head boundary: world height above
        # the knot is offset + local for every point, so the flower heads never
        # detach from their stems while swaying.
        height = self.offset[:, 1] + self.local[:, 1]
        organic = np.isin(self.material, (tb.TULIP_M, tb.STEM_M, tb.LEAF_M, tb.BLOSSOM_M))
        self.anim_bend = np.where(organic, np.clip(height / 4.2, 0.0, 1.3) ** 2, 0.0).astype(np.float32)

        # Stagger the bloom cycle across the 12 tulip heads, with a tiny
        # per-petal offset so each flower opens organically rather than snapping.
        heads = np.flatnonzero(self.kind == tb.TULIP_M)
        phase = np.zeros(len(self.kind), np.float32)
        phase[heads] = np.arange(len(heads)) * 0.55 + rng.uniform(-0.22, 0.22, len(heads))
        self.open_phase = phase.astype(np.float32)

    def animate(self, t: float) -> tuple[np.ndarray, np.ndarray]:
        w = TAU / self.duration
        tulip = self.kind == tb.TULIP_M
        open_item = np.where(tulip, 0.14 + 0.86 * (0.5 - 0.5 * np.cos(2 * w * t + self.open_phase)), 0.0)
        self.current_bloom = float(open_item[tulip].mean())
        opened = open_item[self.item][:, None].astype(np.float32)

        gust = 0.78 + 0.22 * np.sin(w * t + 0.9)
        breeze = 0.10 * gust * np.array([
            np.sin(w * t + 0.4) + 0.30 * np.sin(2 * w * t + 1.7),
            0.0,
            0.55 * np.cos(w * t - 0.3) + 0.20 * np.sin(3 * w * t + 0.5),
        ], np.float32)
        sway = breeze[None, :] * self.anim_bend[:, None]
        return opened, sway


class AnimatedPetals(tb.Petals):
    """Detached petals falling, drifting and spinning on a seamless loop."""

    def __init__(self, duration: float):
        super().__init__()
        self.duration = duration
        rng = np.random.default_rng(tb.SEED + 19)
        n = len(self.level)
        self.spin = rng.integers(-2, 3, n).astype(np.float32) * (TAU / duration)
        self.drift_phase = rng.uniform(0, TAU, n).astype(np.float32)
        self.drift_amp = rng.uniform(0.15, 0.45, n).astype(np.float32)

    def motion(self, t: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        w = TAU / self.duration
        level = (self.level + t / self.duration) % 1.0
        angle = self.angle + self.spin * t
        p = self.drift_phase
        drift = np.stack([
            self.drift_amp * (np.sin(w * t + p) + 0.35 * np.sin(2 * w * t + 2 * p)),
            np.zeros_like(p),
            0.30 * np.cos(w * t + p),
        ], axis=1).astype(np.float32)
        return level, angle, drift


class AnimatedScene(tb.Scene):
    def __init__(self, width: int, height: int, cell_w: int, cell_h: int, duration: float):
        self.duration = duration
        super().__init__(width, height, cell_w, cell_h)

    def _make_bouquet(self, spacing: float) -> tb.Bouquet:
        return AnimatedBouquet(spacing, self.duration)

    def _make_petals(self) -> tb.Petals:
        return AnimatedPetals(self.duration)

    def view(self) -> np.ndarray:
        w = TAU / self.duration
        t = self.time
        self.yaw_offset = 2.4 * math.sin(w * t)
        self.tilt_offset = 1.1 * math.sin(w * t + 0.8)
        self.sun_shift = tb.SUN_SHIFT + 0.60 * math.sin(w * t + 0.3)
        return super().view()


class AnimatedPainter(tb.Painter):
    def __init__(self, width: int, height: int, duration: float):
        self.duration = duration
        super().__init__(width, height)

    def _make_scene(self, width: int, height: int, cell_w: int, cell_h: int) -> tb.Scene:
        return AnimatedScene(width, height, cell_w, cell_h, self.duration)

    def _draw_rays(self) -> None:
        angle, fade, halo = self.ray_map
        w = TAU / self.duration
        shift = 0.35 * math.sin(w * self.time)
        shafts = (0.5 + 0.28 * np.sin(angle * 23 + tb.SUN_SHIFT + shift)
                  + 0.22 * np.sin(angle * 41 - tb.SUN_SHIFT - shift))
        beams = np.clip(shafts, 0, 1) ** 2 * fade
        glow = tb.RAY_LIGHT * (0.75 * beams + 0.55 * halo) * (1.0 + 0.10 * np.sin(2 * w * self.time))
        color = np.maximum(glow[..., None] * tb.rgb(tb.RAY_COLOR), tb.rgb(tb.BACKGROUND)) + self.grain
        small = pygame.surfarray.make_surface(np.clip(color, 0, 255).astype(np.uint8)).convert(self.canvas)
        pygame.transform.smoothscale(small, self.size, self.canvas)

    def _draw_dust(self, material: np.ndarray) -> None:
        w = TAU / self.duration
        phase = self.time / self.duration
        for x0, y0, shade, glow in self.dust:
            x = (x0 + 0.03 * math.sin(w * self.time + TAU * shade)
                 + 0.01 * math.sin(2 * w * self.time + TAU * glow)) % 1.0
            rise = 1.0 + round(glow)
            y = (y0 - rise * phase) % 1.0
            px, py = x * self.size[0], y * self.size[1]
            row, col = int(py // self.cell_h), int(px // self.cell_w)
            if not (0 <= row < material.shape[0] and 0 <= col < material.shape[1]) or material[row, col]:
                continue
            shine = (0.5 + 0.5 * math.sin(TAU * shade + 4 * w * self.time)) ** 2 * math.sin(math.pi * y)
            glyph = self.dust_glyphs[int(glow * 3)]
            glyph.set_alpha(int(255 * shine))
            self.canvas.blit(glyph, glyph.get_rect(center=(round(px), round(py))))

    def _draw_hud(self, bloom: float, letters: int) -> None:
        font, margin = self.hud_font, round(tb.HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((tb.USERNAME, tb.HUD_COLOR),
                 (f"tulips {len(tb.TULIPS)}   bloom {bloom:4.0%}", tb.HUD_DIM),
                 (f"letters {letters:,}   {self.time % self.duration:04.1f}s / {self.duration:04.1f}s", tb.HUD_DIM))
        top = self.size[1] - margin - line * len(lines)
        for i, (s, color) in enumerate(lines):
            self.canvas.blit(font.render(s, True, color), (margin, top + i * line))


# ---------------------------------------------------------------------------
# Minimal standalone GIF89a writer (stdlib + numpy only, 256-color palette)
# ---------------------------------------------------------------------------

def gif_palette() -> list[tuple[int, int, int]]:
    pal = [(r * 51, g * 51, b * 51) for r in range(6) for g in range(6) for b in range(6)]
    pal += [(round(i * 255 / 39),) * 3 for i in range(40)]
    return pal


def quantize(frame: pygame.Surface, palette: np.ndarray) -> bytes:
    rgb = pygame.surfarray.array3d(frame).transpose(1, 0, 2).reshape(-1, 3).astype(np.int16)
    out = np.empty(len(rgb), np.uint8)
    for start in range(0, len(rgb), 8192):
        chunk = rgb[start:start + 8192]
        dist = np.sum((chunk[:, None, :] - palette[None, :, :]) ** 2, axis=2)
        out[start:start + 8192] = np.argmin(dist, axis=1)
    return out.tobytes()


def lzw_encode(indices: bytes, min_code_size: int = 8) -> bytes:
    clear, eoi = 1 << min_code_size, (1 << min_code_size) + 1
    code_size, next_code = min_code_size + 1, eoi + 1
    table: dict[int, int] = {}
    out = bytearray()
    bits, count = 0, 0

    def emit(code: int) -> None:
        nonlocal bits, count
        bits |= code << count
        count += code_size
        while count >= 8:
            out.append(bits & 0xFF)
            bits >>= 8
            count -= 8

    emit(clear)
    prefix = indices[0]
    for pixel in indices[1:]:
        key = (prefix << 8) | pixel
        found = table.get(key)
        if found is not None:
            prefix = found
        else:
            emit(prefix)
            if next_code < 4096:
                table[key] = next_code
                next_code += 1
                # The decoder's table lags one entry behind the encoder's.
                if next_code > (1 << code_size) and code_size < 12:
                    code_size += 1
            else:
                emit(clear)
                table.clear()
                code_size, next_code = min_code_size + 1, eoi + 1
            prefix = pixel
    emit(prefix)
    emit(eoi)
    if count:
        out.append(bits & 0xFF)
    return bytes(out)


def gif_blocks(data: bytes) -> bytes:
    out = bytearray()
    for i in range(0, len(data), 255):
        chunk = data[i:i + 255]
        out.append(len(chunk))
        out += chunk
    out.append(0)
    return bytes(out)


class GifWriter:
    def __init__(self, path: Path, width: int, height: int, delay_cs: int):
        self.file = open(path, "wb")
        self.delay = max(2, delay_cs)
        pal = gif_palette()
        self.palette = np.array(pal, np.int16)
        header = b"GIF89a" + struct.pack("<HHBBB", width, height, 0xF7, 0, 0)
        header += b"".join(bytes(c) for c in pal)
        # NETSCAPE2.0: loop forever
        header += b"\x21\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00"
        self.file.write(header)

    def add_frame(self, surface: pygame.Surface) -> None:
        indices = quantize(surface, self.palette)
        packed = lzw_encode(indices, 8)
        gce = b"\x21\xf9\x04" + struct.pack("<HHB", 0, self.delay, 0) + b"\x00"
        desc = b"\x2c" + struct.pack("<HHHHB", 0, 0, surface.get_width(), surface.get_height(), 0)
        self.file.write(gce + desc + bytes([8]) + gif_blocks(packed))

    def close(self) -> None:
        self.file.write(b"\x3b")
        self.file.close()


def show(image: pygame.Surface) -> None:
    desk_w, desk_h = pygame.display.get_desktop_sizes()[0]
    fit = min(1.0, desk_w * 0.95 / image.get_width(), desk_h * 0.88 / image.get_height())
    size = (round(image.get_width() * fit), round(image.get_height() * fit))
    window = pygame.display.set_mode(size)
    pygame.display.set_caption("Tulip Bouquet (animated) - Esc to quit")
    clock = pygame.time.Clock()
    return clock, window, size


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Animated ASCII tulip bouquet")
    p.add_argument("--width", type=int, default=720, help="render width (default 720)")
    p.add_argument("--height", type=int, default=1280, help="render height (default 1280)")
    p.add_argument("--fps", type=int, default=18, help="frames per second (default 18)")
    p.add_argument("--duration", type=float, default=12.0, help="seamless loop length in seconds (default 12)")
    p.add_argument("--gif", type=Path, help="export a looping GIF instead of opening a window")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        pygame.display.set_mode((1, 1), pygame.HIDDEN)
        print(" preparing bouquet...")
        painter = AnimatedPainter(args.width, args.height, args.duration)
        if args.gif:
            count = max(2, round(args.duration * args.fps))
            writer = GifWriter(args.gif, args.width, args.height, round(100 / args.fps))
            try:
                for i in range(count):
                    t = i * args.duration / count
                    writer.add_frame(painter.draw(t))
                    if i % 10 == 0 or i == count - 1:
                        print(f"  frame {i + 1}/{count}", flush=True)
            finally:
                writer.close()
            print(f"Saved: {args.gif}")
            return

        clock, window, size = show(painter.draw(0.0))
        start = time.perf_counter()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    return
            t = (time.perf_counter() - start) % args.duration
            frame = painter.draw(t)
            window.blit(pygame.transform.smoothscale(frame, size), (0, 0))
            pygame.display.flip()
            clock.tick(args.fps)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
