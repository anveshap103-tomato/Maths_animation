# Matrices & Matrix Operations — M3 Animation

An editable 16:9 educational animation introducing matrix dimensions and entries, addition, scalar multiplication, matrix multiplication, compatibility, and non-commutativity. The complete rendered video is provided as a 1080p MP4 with a quiet instrumental music bed.

## Project files

- `Matrices_Code/main_video.py` and `scene_*.py` — editable animation source
- `Matrices_Code/styles.py` — shared visual style, student details, and matrix helpers
- `Matrices_Code/build_video.py` — render and audio-mix workflow
- `Matrices_Code/generate_storyboard_pdf.py` — storyboard PDF generator
- `Matrices_Code/relaxing_atlasaudio_631943.mp3` — licensed background music
- `Matrices_Storyboard.pdf` — six-scene storyboard
- `Matrices_Video.mp4` — final rendered video

## Setup and rendering

Requires Python 3.12+, FFmpeg, Cairo, and Pango. Install the Python packages from `Matrices_Code/requirements.txt`, then render with:

```bash
python Matrices_Code/build_video.py --quality h
```

Render one scene for layout review:

```bash
cd Matrices_Code
python -m manim -qh --fps 30 scene_6_summary.py Scene6Summary
```

Regenerate the storyboard with:

```bash
python Matrices_Code/generate_storyboard_pdf.py
```

## Music credit and license

“Relaxing” by AtlasAudio, downloaded from [Pixabay](https://pixabay.com/music/ambient-relaxing-631943/), used under the [Pixabay Content License](https://pixabay.com/service/license-summary/). The creator page identifies the track as Content ID registered. Attribution is included in the closing frame. The track is mixed quietly beneath the animation.

## AI-use disclosure

AI assistance was used for code and storyboard development. The mathematical content and student details are retained in the project and final video.
