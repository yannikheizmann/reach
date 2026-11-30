"""Trailer frames -> 1080p60 mp4, a 15 s README teaser (webp) and a poster.

Usage: encode.py <frames-dir> <out-dir>
"""
import json, os, subprocess, sys
d, out = sys.argv[1], sys.argv[2]
stem = os.path.join(out, "trailer")
ts = json.load(open(os.path.join(d, "times.json")))
lines = []
for i, t in enumerate(ts):
    dur = (ts[i + 1] - t) if i + 1 < len(ts) else 0.5
    lines += [f"file '{d}/{i + 1:05d}.jpg'", f"duration {max(dur, 0.001):.4f}"]
lines.append(f"file '{d}/{len(ts):05d}.jpg'")
open(f"{d}/concat.txt", "w").write("\n".join(lines) + "\n")
run = lambda *a: subprocess.run(a, check=True, capture_output=True)
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{d}/concat.txt",
    "-vf", "fps=60,scale=1920:1080:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{stem}.mp4")
run("ffmpeg", "-y", "-ss", "4.6", "-t", "15", "-i", f"{stem}.mp4", "-vf", "fps=20,scale=1280:720:flags=lanczos",
    "-c:v", "libwebp", "-lossless", "0", "-quality", "76", "-compression_level", "6", "-loop", "0", "-an",
    os.path.join(out, "teaser.webp"))
run("ffmpeg", "-y", "-ss", "21", "-i", f"{stem}.mp4", "-frames:v", "1", f"{stem}-poster.png")
for f in (f"{stem}.mp4", os.path.join(out, "teaser.webp")):
    print(os.path.basename(f), round(os.path.getsize(f) / 1e6, 2), "MB")
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,r_frame_rate:format=duration",
                      "-of", "compact", f"{stem}.mp4"], capture_output=True, text=True).stdout.strip())
