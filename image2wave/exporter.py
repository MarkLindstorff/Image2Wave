from __future__ import annotations

from pathlib import Path
import numpy as np
from scipy.io import wavfile


def normalize_global(frames: np.ndarray, peak: float = 0.999) -> np.ndarray:

    frames = np.asarray(frames, dtype=np.float32)

    max_abs = float(np.max(np.abs(frames)))
    if max_abs <= 0.0:
        return frames

    gain = peak / max_abs
    return (frames * gain).astype(np.float32)


def export_wavetable_wav(
    frames: np.ndarray,
    out_path: str | Path,
    sample_rate: int = 44100,
) -> Path:

    frames = np.asarray(frames, dtype=np.float32)

    if frames.ndim != 2:
        raise ValueError(f"Expected (num_frames, frame_size), got {frames.shape}")

    out_path = Path(out_path)

    mono = frames.reshape(-1)  # concatenate
    wavfile.write(out_path, sample_rate, mono)  # float32 WAV supported by scipy
    return out_path