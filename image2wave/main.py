from __future__ import annotations

import sys
from pathlib import Path

from .image_loader import load_image
from .heightmap import image_to_heightmap, heightmap_stats
from .wavetable import slice_heightmap_to_frames
from .exporter import normalize_global, export_wavetable_wav


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: image2wave <path-to-image> [out.wav]")
        return 2

    image_path = Path(sys.argv[1])

    if len(sys.argv) >= 3:
        out_wav = Path(sys.argv[2])
    else:
        export_dir = Path("exports")
        export_dir.mkdir(parents=True, exist_ok=True)
        out_wav = export_dir / f"{image_path.stem}.wav"

    img = load_image(image_path)
    heightmap = image_to_heightmap(img)
    stats = heightmap_stats(heightmap)

    print(f"Loaded: {image_path.name}")
    print(f"Heightmap: shape={heightmap.shape} stats={stats}")

    frames = slice_heightmap_to_frames(
        heightmap,
        num_frames=256,
        frame_size=2048,
        loop_crossfade=16,   # small safety crossfade
    )

    frames = normalize_global(frames, peak=0.999)

    written = export_wavetable_wav(frames, out_wav, sample_rate=44100)

    print(f"Frames: {frames.shape} (num_frames, frame_size)")
    print(f"Exported WAV: {written}")

    return 0


def cli() -> None:
    raise SystemExit(main())


if __name__ == "__main__":
    cli()