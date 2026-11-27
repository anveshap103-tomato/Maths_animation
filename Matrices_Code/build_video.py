"""Render the animation and mix in the project's licensed instrumental track."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
REPO_ROOT = CODE_DIR.parent
DEFAULT_OUTPUT = REPO_ROOT / "Matrices_Video.mp4"
MUSIC = CODE_DIR / "relaxing_atlasaudio_631943.mp3"


def probe_media(path: Path) -> dict:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels", "-of", "json", str(path)],
        check=True, capture_output=True, text=True,
    )
    return json.loads(res.stdout)


def main():
    parser = argparse.ArgumentParser(description="Render the Matrices & Matrix Operations animation.")
    parser.add_argument("--quality", choices=["l", "m", "h"], default="h", help="Manim quality: l=480p15, m=720p30, h=1080p30")
    parser.add_argument("--scene", default="MatricesFullVideo", help="Scene class name in main_video.py")
    parser.add_argument("--file", default="main_video.py", help="Manim Python file inside Matrices_Code/")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT), help="Destination path for the final MP4")
    args = parser.parse_args()

    if not MUSIC.exists():
        raise FileNotFoundError(f"Licensed background track missing: {MUSIC}")
    env = os.environ.copy()
    env["PATH"] = f"/opt/homebrew/bin:{env.get('PATH', '')}"
    quality_flag = f"-q{args.quality}"
    fps = "30" if args.quality in {"m", "h"} else "15"
    cmd = [sys.executable, "-m", "manim", quality_flag, "--fps", fps, str(CODE_DIR / args.file), args.scene]
    print(f"Rendering animation: {' '.join(cmd)}")
    subprocess.run(cmd, cwd=str(CODE_DIR), env=env, check=True)

    quality_folder = {"l": "480p15", "m": "720p30", "h": "1080p30"}[args.quality]
    rendered = CODE_DIR / "media" / "videos" / Path(args.file).stem / quality_folder / f"{args.scene}.mp4"
    if not rendered.exists():
        matches = list((CODE_DIR / "media" / "videos" / Path(args.file).stem).rglob(f"{args.scene}.mp4"))
        if not matches:
            raise FileNotFoundError(f"Could not locate rendered MP4 for {args.scene}")
        rendered = matches[0]

    duration = float(probe_media(rendered)["format"]["duration"])
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".mp4", dir=output.parent, delete=False) as temp_file:
        mixed = Path(temp_file.name)
    fade_start = max(0.0, duration - 2.5)
    mix_cmd = [
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(MUSIC), "-i", str(rendered),
        "-filter_complex", f"[0:a]volume=0.08,afade=t=in:st=0:d=2,afade=t=out:st={fade_start:.3f}:d=2.5,atrim=duration={duration:.3f}[a]",
        "-map", "1:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(mixed),
    ]
    print("Mixing quiet instrumental track under the animation.")
    subprocess.run(mix_cmd, check=True)
    shutil.move(str(mixed), output)
    output.chmod(0o644)
    if output == DEFAULT_OUTPUT.resolve():
        shutil.copy2(output, REPO_ROOT / "MatricesAndMatrixOperations_Video.mp4")
    info = probe_media(output)
    print(f"Final video: {output} ({float(info['format']['duration']):.2f}s)")
    for stream in info.get("streams", []):
        print(f"Stream #{stream['index']} ({stream['codec_type']}): {stream}")


if __name__ == "__main__":
    main()
