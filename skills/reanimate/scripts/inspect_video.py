#!/usr/bin/env python3
"""Deterministic video analyzer (.mp4 and .mov) for the Reanimate skill."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SUPPORTED_EXTENSIONS = {".mp4", ".mov", ".m4v", ".webm"}


def run_cmd(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def probe_video(video_path):
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return {"error": "ffprobe_not_found"}

    code, out, err = run_cmd([
        ffprobe, "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,nb_frames,duration",
        "-show_entries", "format=duration,format_name", "-of", "json", str(video_path),
    ])
    if code != 0:
        return {"error": err or "ffprobe_failed"}

    data = json.loads(out)
    stream = (data.get("streams") or [{}])[0]
    fmt = data.get("format") or {}

    def parse_rate(rate_str):
        if not rate_str or rate_str == "0/0":
            return None
        if "/" in rate_str:
            num, den = rate_str.split("/", 1)
            den_f = float(den)
            return round(float(num) / den_f, 3) if den_f else None
        return round(float(rate_str), 3)

    duration = stream.get("duration") or fmt.get("duration")
    return {
        "format": fmt.get("format_name"),
        "width": int(stream.get("width", 0)),
        "height": int(stream.get("height", 0)),
        "fps": parse_rate(stream.get("avg_frame_rate")) or parse_rate(stream.get("r_frame_rate")),
        "durationSec": round(float(duration), 3) if duration else None,
        "frameCount": int(stream["nb_frames"]) if str(stream.get("nb_frames", "")).isdigit() else None,
    }


def extract_frames(video_path, duration_sec, out_dir, num_frames=8):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg or not duration_sec or duration_sec <= 0:
        return []

    out_dir.mkdir(parents=True, exist_ok=True)
    frames = []
    for idx in range(num_frames):
        ratio = idx / max(1, num_frames - 1)
        ts = max(0.0, min(duration_sec - 0.02, duration_sec * ratio))
        frame_path = out_dir / f"frame_{idx:02d}_{int(ratio * 100):03d}pct.png"
        code, _, _ = run_cmd([
            ffmpeg, "-y", "-ss", f"{ts:.3f}", "-i", str(video_path),
            "-frames:v", "1", "-q:v", "2", str(frame_path),
        ])
        if code == 0 and frame_path.exists():
            frames.append({
                "index": idx,
                "percent": round(ratio * 100, 1),
                "timestampSec": round(ts, 3),
                "file": str(frame_path),
            })
    return frames


def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def sample_frame_zones(frame_path):
    try:
        from PIL import Image
    except ImportError:
        return {"note": "Pillow not installed; inspect PNG frames visually"}

    img = Image.open(frame_path).convert("RGB")
    w, h = img.size

    def avg_box(x0, y0, x1, y1):
        crop = img.crop((int(w * x0), int(h * y0), max(int(w * x0) + 1, int(w * x1)), max(int(h * y0) + 1, int(h * y1))))
        small = crop.resize((1, 1))
        return rgb_to_hex(small.getpixel((0, 0)))

    return {
        "topEdge": avg_box(0.2, 0.0, 0.8, 0.12),
        "upperMid": avg_box(0.2, 0.25, 0.8, 0.45),
        "center": avg_box(0.4, 0.4, 0.6, 0.6),
        "leftEdge": avg_box(0.0, 0.3, 0.15, 0.7),
        "rightEdge": avg_box(0.85, 0.3, 1.0, 0.7),
        "lowerBand": avg_box(0.2, 0.65, 0.8, 0.85),
        "bottomEdge": avg_box(0.2, 0.88, 0.8, 1.0),
    }


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python3 inspect_video.py <video_file.mp4|.mov> [num_frames]"}, indent=2))
        sys.exit(1)

    video_path = Path(sys.argv[1])
    num_frames = int(sys.argv[2]) if len(sys.argv) > 2 else 8

    if not video_path.exists():
        print(json.dumps({"error": f"File not found: {video_path}"}, indent=2))
        sys.exit(1)

    if video_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        print(json.dumps({"warning": f"Unusual extension {video_path.suffix}; attempting ffprobe anyway"}))

    meta = probe_video(video_path)
    out_dir = Path(os.environ.get("REANIMATE_OUT_DIR", ".reanimate_frames"))
    frames = extract_frames(video_path, meta.get("durationSec"), out_dir, num_frames=num_frames)
    for f in frames:
        f["zoneColors"] = sample_frame_zones(f["file"])

    print(json.dumps({"video": str(video_path), "metadata": meta, "frames": frames}, indent=2))


if __name__ == "__main__":
    main()
