from __future__ import annotations
from pathlib import Path
from PIL import Image

def load_image(path: str | Path) -> Image.Image:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Image not found: {p}")
    if p.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        raise ValueError(f"Unsupported file type: {p.suffix} (use png/jpg/jpeg)")
    try:
        img = Image.open(p).convert("RGB")
    except Exception as e:
        raise RuntimeError(f"Could not open image: {p}") from e
    return img