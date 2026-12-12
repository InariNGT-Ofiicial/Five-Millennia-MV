"""Run from any directory with the Windows render environment installed."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
APP = ROOT / "work" / "长卷掠城"

def main():
    parser = argparse.ArgumentParser(description="上下五千年 · 掠城版")
    parser.add_argument("task", choices=["sample", "posters", "render", "finish", "full", "verify"])
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--parts", nargs="+", help="render only, e.g. capital2 capital3")
    parser.add_argument("--song", type=Path)
    parser.add_argument("--lrc", type=Path)
    parser.add_argument("--bin", type=Path, help="folder containing ffmpeg.exe and ffprobe.exe")
    args = parser.parse_args()
    if args.jobs < 1 or (args.parts and args.task != "render"):
        parser.error("Use --jobs >= 1 and --parts only with render.")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", PYTHONUTF8="1")
    for key, path in (("MV_SONG", args.song), ("MV_LRC", args.lrc), ("MEDIA_BIN", args.bin)):
        if path:
            env[key] = str(path.resolve())
    for key in ("MV_SONG", "MV_LRC", "MEDIA_BIN", "MV_OUTPUT", "WOOD_TEMP"):
        if env.get(key):
            env[key] = str(Path(env[key]).expanduser().resolve())
    task = args.task
    if task in ("finish", "full", "verify"):
        for key in ("MV_SONG", "MV_LRC"):
            if not Path(env.get(key, "")).is_file():
                parser.error(f"Set {key} or pass --{key[3:].lower()} pointing to your local file.")
    if task in ("posters", "finish", "full", "verify"):
        for exe in ("ffmpeg.exe", "ffprobe.exe"):
            if "MEDIA_BIN" in env:
                found = (Path(env["MEDIA_BIN"]) / exe).is_file()
            else:
                found = shutil.which(exe)
            if not found:
                parser.error(f"Could not find {exe}. Use --bin with your FFmpeg folder.")
    def run(*argv):
        print(">", *argv, flush=True)
        subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, argv)], cwd=APP, env=env, check=True)

    if task == "sample":
        run("epic.py", "sample", "capital", 480, 3, "bloom", 161.067, 161.10, 161.20)
        print(Path(env.get("WOOD_TEMP", ROOT / "render")) / "bloom.jpg")
    if task == "posters":
        run(APP.parent / "掠城发布" / "poster.py", ROOT / "outputs" / "封面", "full")
    if task in ("render", "full"):
        run("epic.py", "run", args.jobs, *(args.parts or ["all"]))
    if task in ("finish", "full", "verify"):
        run("recheck.py")
    if task in ("finish", "full"):
        run("folios.py")
        run("finish.py", "subs", "join", "lyrics", "review")
        run("hero_reel.py")
        run("hero_reel.py", "board")
        run("rider_plate.py")
    if task in ("finish", "full", "verify"):
        run("verify.py")

if __name__ == "__main__":
    main()
