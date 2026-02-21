from __future__ import annotations

import numpy as np


def resample_1d(signal: np.ndarray, target_length: int) -> np.ndarray:
    signal = np.asarray(signal, dtype=np.float32)

    original_length = signal.shape[0]
    if original_length == target_length:
        return signal

    x_old = np.linspace(0.0, 1.0, original_length, endpoint=True)
    x_new = np.linspace(0.0, 1.0, target_length, endpoint=True)
    return np.interp(x_new, x_old, signal).astype(np.float32)


def sample_column_linear(heightmap: np.ndarray, x: float) -> np.ndarray:
    H, W = heightmap.shape
    x0 = int(np.floor(x))
    x1 = min(x0 + 1, W - 1)
    t = float(x - x0)

    col0 = heightmap[:, x0].astype(np.float32, copy=False)
    col1 = heightmap[:, x1].astype(np.float32, copy=False)
    return (1.0 - t) * col0 + t * col1


def remove_dc(frame: np.ndarray) -> np.ndarray:
    return (frame - float(frame.mean())).astype(np.float32)


def crossfade_loop(frame: np.ndarray, fade: int = 16) -> np.ndarray:

    if fade <= 0:
        return frame
    if fade * 2 >= frame.shape[0]:
        return frame

    out = frame.copy()
    a = np.linspace(0.0, 1.0, fade, endpoint=True).astype(np.float32)

    start = out[:fade]
    end = out[-fade:]

    # Blend start toward end, and end toward start
    out[:fade] = (1.0 - a) * start + a * end
    out[-fade:] = (1.0 - a) * end + a * start
    return out


def slice_heightmap_to_frames(
    heightmap: np.ndarray,
    num_frames: int = 256,
    frame_size: int = 2048,
    loop_crossfade: int = 0,   # try 0 first; 16 or 32 if you hear clicks
) -> np.ndarray:

    if heightmap.ndim != 2:
        raise ValueError(f"Expected 2D heightmap, got shape {heightmap.shape}")

    H, W = heightmap.shape
    if W < 2:
        raise ValueError("Heightmap width must be at least 2 pixels to slice frames.")

    # Fractional x positions across the image width
    xs = np.linspace(0.0, float(W - 1), num_frames, endpoint=True)

    frames = np.zeros((num_frames, frame_size), dtype=np.float32)

    for i, x in enumerate(xs):
        column_01 = sample_column_linear(heightmap, float(x))     # (H,) 0..1
        bipolar = column_01 * 2.0 - 1.0                           # (H,) -1..1
        frame = resample_1d(bipolar, frame_size)                  # (frame_size,)
        frame = remove_dc(frame)

        if loop_crossfade > 0:
            frame = crossfade_loop(frame, fade=loop_crossfade)

        frames[i] = frame

    return frames