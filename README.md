# Image2Wave

**Image2Wave** is a Python tool that converts an image (JPG/PNG) into a **WAV file** that can be used as a **wavetable** in synthesizers such as Serum.

The project currently runs as a **CLI tool**, with potential plans for a **GUI with drag-and-drop** in the future.

---

## Concept

The goal is to transform any image into sound in a predictable and controllable way:

- Image → heightmap (brightness data)
- Brightness → amplitude
- Scanlines → wavetable frames
- Output → WAV file ready for wavetable import

---

## Conversion Method: Scanline

The current implementation uses the **scanline method**:

- The image is converted to grayscale
- Columns are sampled across the image width
- Each sampled column becomes one waveform cycle
- Brightness (`0..1`) is mapped to amplitude (`-1..1`)
- Frames are resampled to a fixed size
- DC offset is removed
- Global normalization is applied
- Frames are concatenated into a mono WAV file

### Default wavetable format

- **256 frames**
- **2048 samples per frame**
- **44.1 kHz**
- **32-bit float WAV**
- Small loop crossfade (16 samples) enabled

This format works well for wavetable synthesizers like Serum.

---

## Usage

### Install dependencies
Make sure to run:

```bash
uv sync
```

So that dependencies are installed

### Run the tool
```bash
uv run image2wave input.png
```

Outputs will be saved to:
```code
exports/input.wav
```

To specify custom output:
```bash
uv run image2wave input.png custom_output.wav
```

## File structure

```code
image2wave/
├── image2wave/
│   ├── __init__.py
│   ├── main.py
│   ├── image_loader.py
│   ├── heightmap.py
│   ├── wavetable.py
│   └── exporter.py
├── exports/
├── pyproject.toml
└── README.md
```