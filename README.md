# Image2Wave

**Image2Wave** er et Python-værktøj, der konverterer et billede (JPG/PNG) til en **WAV-fil**, der kan bruges som **wavetable** i synthesizere.

Projektet er designet til først at køre som **CLI-tool**, og senere (evt.) få en **GUI med drag’n’drop**.

---

## Idéen (kort fortalt)

Jeg vil kunne tage et vilkårligt billede og omdanne det til lyd på en forudsigelig måde:

- Billede → “heightmap” / lysstyrke-data
- Lysstyrke → amplitude
- Rækker af pixels → wavetable-cyklusser
- Output → WAV (PCM), klar til wavetable-brug

---

## Valgt metode: Scanline

Den valgte konvertering er **scanline-metoden**:

- **Én række pixels = én waveform-cyklus**
- **Pixel brightness = amplitude**
- Til sidst:
  - normaliser amplitude til `-1..1`
  - skriv som PCM
  - gem som `.wav`

---

## TODO / Roadmap

### MVP (CLI)
- [ ] Lav script der konverterer billede (JPG/PNG) til heightmap / lysstyrke-data  
- [ ] Lav script der konverterer heightmap til WAV-fil der kan bruges som wavetable  
- [ ] Skal kunne køres via CLI

### Mulige forbedringer
- [ ] Perfekt looping (fase-kontinuitet / fade / smoothing)
- [ ] Mulighed for mono/stereo output
- [ ] Wavetable-bank (flere cyklusser i én fil / flere filer)
- [ ] Parametre: størrelse, ant. samples pr. cyklus, interpolation, smoothing, normalisering osv.

### GUI (evt.)
- [ ] Drag’n’drop GUI

Mulige frameworks:
- Tkinter → simpelt og indbygget
- PyQt / PySide → mere “pro”
- DearPyGui → god til audio-tools
- Web-UI med Python backend → fleksibelt

---

## Kreative valg (vigtige beslutninger)

Dette projekt handler i høj grad om mappingen fra billede → lyd:

- Hvordan mappe billede → waveform?
- Skal én pixelrække = én wavetable?
- Skal hele billedet = wavetable-bank?
- Skal output være mono eller stereo?
- Skal den loope perfekt?

**Nuværende valg:** Scanline (1 række = 1 cyklus, brightness → amplitude)

---

## CLI (planlagt brug)

> Kommandoer/flags er ikke implementeret endnu – dette er en foreslået form.

Eksempel:
```bash
image2wave input.png -o output.wav --samples 2048 --rows 64 --mono