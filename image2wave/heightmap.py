from __future__ import annotations
import numpy as np
from PIL import Image

## Convert any PIL image to 8-bit grayscale
def to_grayscale(img: Image.Image) -> Image.Image:
    return img.convert("L")

## Convert an 8-bit grayscale PIL image ("L") to a 2D float32 numpy array in [0.0, 1.0].
## Returns: heightmap: shape (H, W), dtype float32, values in [0.0, 1.0]
def grayscale_to_heightmap(gray: Image.Image) -> np.ndarray:

    if gray.mode != "L":
        raise ValueError(f"Expected grayscale image mode 'L', got: {gray.mode}")
    
    ## array unsigned 8-bit
    arr_u8 = np.asarray(gray, dtype=np.uint8)
    heightmap = arr_u8.astype(np.float32) / 255.0
    return heightmap

## Convenience function: RGB/RGBA/etc -> grayscale -> heightmap.
def image_to_heightmap(img: Image.Image) -> np.ndarray:
    gray = to_grayscale(img)
    return grayscale_to_heightmap(gray)

def heightmap_stats(heightmap: np.ndarray) -> dict[str, float]:
    if heightmap.ndim != 2:
        raise ValueError(f"Expected 2D heightmap, got shape: {heightmap.shape}")
    
    return {
        "min": float(heightmap.min()),
        "max": float(heightmap.max()),
        "mean": float(heightmap.mean()),
        "std": float(heightmap.std()),
    }