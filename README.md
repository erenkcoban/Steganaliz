# Steganalysis / Steganography Experiments

This repository contains a collection of experimental Python scripts related to steganography. The project explores multiple approaches for hiding and extracting secret messages in audio, image, and video files.

Important note: despite the repository name, the code is focused mostly on steganography techniques (message embedding/extraction), not full steganalysis.

## Project Goal

The main purpose of this repository is educational experimentation with several steganography methods:

- LSB (Least Significant Bit) for audio and video
- JPEG DCT-based embedding
- BPCS-style image embedding
- Edge/mask-based image embedding
- Heuristic high-variance region embedding

This project appears to be a study or coursework-style repository rather than a polished production application.

## Repository Structure

```text
Steganaliz/
|- main.py
|- indir.jpeg
|- stek_analaiz/
   |- stek_analaiz/
      |- bpcd_steganography/
      |- dct_stenagoraphy/
      |- lsb_stenography/
      |- mask_steganography/
      |- sez_steganography/
```

## What Each Part Does

### `main.py`
Contains draft implementations of LSB-based hiding and extraction for:

- WAV audio files
- Video frames

This file looks like a prototype or summary script. It is not fully ready to run as-is because it contains at least one import issue (`opencv2` vs `cv2`) and some text encoding problems.

### `stek_analaiz/stek_analaiz/lsb_stenography`
Contains LSB-based scripts and sample media files.

Key file:
- `lsb_tool.py`: command-line tool for embedding and extracting messages in audio and video files.

Examples of supported actions:
- Embed a message into a WAV file
- Extract a message from a WAV file
- Embed a message into the first frame of a video
- Extract a message from a stego video

### `stek_analaiz/stek_analaiz/dct_stenagoraphy`
Contains a JPEG DCT-based embedding approach.

Key file:
- `jpeg_embed.py`: hides data inside JPEG DCT coefficient LSBs using `jpegio`

This method works in the frequency domain rather than directly modifying pixel values.

### `stek_analaiz/stek_analaiz/bpcd_steganography`
Contains BPCS-style image embedding and extraction.

Key files:
- `bpcs_embed.py`
- `bpcs_extract.py`

The scripts divide a grayscale image into 8x8 blocks and use complex bit-planes to store secret bits.

### `stek_analaiz/stek_analaiz/mask_steganography`
Contains an edge-mask-based hiding approach.

Key files:
- `mask_embed.py`
- `mask_extract.py`

These scripts use Sobel edge detection and embed message bits into edge-heavy regions where changes are less visually noticeable.

### `stek_analaiz/stek_analaiz/sez_steganography`
Contains a heuristic image embedding approach.

Key files:
- `heuristic_embed.py`
- `heuristic_extract.py`

This method chooses image blocks with relatively high variance and stores bits in those visually busy regions.

## Requirements

The repository includes experimental scripts that rely on the following Python packages:

- `numpy`
- `Pillow`
- `opencv-python`
- `scipy`
- `jpegio`

Install them with:

```bash
pip install -r requirements.txt
```

## Example Usage

### LSB Tool

```bash
python stek_analaiz/stek_analaiz/lsb_stenography/lsb_tool.py embed --type audio --cover input.wav --output stego.wav --message "secret"
```

```bash
python stek_analaiz/stek_analaiz/lsb_stenography/lsb_tool.py extract --type audio --stego stego.wav
```

### Mask-Based Image Embedding

Run from the `mask_steganography` directory:

```bash
python mask_embed.py
python mask_extract.py
```

### BPCS-Style Embedding

Run from the `bpcd_steganography` directory:

```bash
python bpcs_embed.py
python bpcs_extract.py
```

## Known Issues

This repository is useful as an experimental reference, but it currently has several issues that should be cleaned up if you plan to maintain it publicly:

- inconsistent folder and file naming (`stek_analaiz`, `stenagoraphy`, `bpcd`)
- encoding problems in comments and printed Turkish text
- embedded `.venv` directories inside subfolders
- IDE files (`.idea`) present in the project
- prototype code in `main.py` that likely does not run without fixes
- sample generated media files mixed with source files

## Suggested Next Cleanup Steps

If you want to improve the repository after publishing, these are the highest-value steps:

1. Rename folders and files for consistency.
2. Remove nested virtual environments from version control.
3. Fix text encoding issues and standardize UTF-8.
4. Correct import/runtime issues in `main.py`.
5. Separate sample assets from generated output files.
6. Add a license if you want others to reuse the code.

## GitHub Upload Steps

```bash
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

## Disclaimer

This repository is best understood as an educational steganography experiment set, not a security-audited or production-ready toolkit.
