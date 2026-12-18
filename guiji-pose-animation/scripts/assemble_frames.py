"""Assemble drawn sprite-sheet poses into an MP4 with exact frame holds.

Python handles the timeline only. FFmpeg performs every crop, placement, and
encoding operation; the input sheets stay untouched.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Tile:
    path: Path
    crop: tuple[int, int, int, int]
    scale_width: int
    scale_height: int
    place_x: int
    place_y: int


@dataclass(frozen=True)
class Hold:
    cell: Tile
    count: int


@dataclass(frozen=True)
class Sheet:
    path: Path
    columns: tuple[int, ...]
    rows: tuple[int, ...]
    scale: float
    offset: tuple[int, int]
    crop: tuple[int, int, int, int] | None


@dataclass(frozen=True)
class Timeline:
    width: int
    height: int
    fps: int
    background: str
    audio: Path | None
    holds: tuple[Hold, ...]

    @property
    def frames(self) -> int:
        return sum(hold.count for hold in self.holds)


def require_int(value: object, label: str, lowest: int | None = None) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{label} must be an integer.")
    if lowest is not None and value < lowest:
        raise ValueError(f"{label} must be at least {lowest}.")
    return value


def pixels(value: object, length: int, label: str) -> tuple[int, ...]:
    if not isinstance(value, (tuple, list)) or len(value) != length:
        raise ValueError(f"{label} must have {length} integer elements.")
    return tuple(require_int(part, label) for part in value)


def locate(folder: Path, filename: str) -> Path:
    path = (folder / filename).resolve(strict=True)
    if not path.is_file():
        raise ValueError(f"Expected an input file: {path}")
    return path


def run(command: list[str]) -> str:
    child = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if child.returncode:
        raise RuntimeError(child.stderr.strip() or f"{command[0]} exited with {child.returncode}.")
    return child.stdout


def dimensions(path: Path) -> tuple[int, int]:
    raw = run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height", "-of", "json", str(path),
    ])
    streams = json.loads(raw).get("streams", [])
    if not streams:
        raise ValueError(f"No image stream found in {path}.")
    return streams[0]["width"], streams[0]["height"]


def edges(settings: dict, axis: str, dimension: int) -> tuple[int, ...]:
    explicit = settings.get(f"{axis}_edges")
    if explicit is None:
        cells_key = "cols" if axis == "x" else "rows"
        count = require_int(settings.get(cells_key, 3 if axis == "x" else 2), cells_key, 1)
        result = tuple(round(dimension * index / count) for index in range(count + 1))
    else:
        if not isinstance(explicit, list) or len(explicit) < 2:
            raise ValueError(f"{axis}_edges must contain at least two integer coordinates.")
        result = pixels(explicit, len(explicit), f"{axis}_edges")
    if result[0] < 0 or result[-1] > dimension or any(a >= b for a, b in zip(result, result[1:])):
        raise ValueError(f"{axis}_edges must increase and remain inside the source image.")
    return result


def open_sheet(folder: Path, settings: dict, default_scale: float) -> Sheet:
    path = locate(folder, settings["path"])
    width, height = dimensions(path)
    scale = float(settings.get("scale", default_scale))
    if not math.isfinite(scale) or scale <= 0:
        raise ValueError(f"Invalid scale for {path.name}.")
    crop = pixels(settings["crop"], 4, "sheet crop") if "crop" in settings else None
    return Sheet(
        path=path, columns=edges(settings, "x", width), rows=edges(settings, "y", height),
        scale=scale, offset=pixels(settings.get("offset", [0, 0]), 2, "sheet offset"), crop=crop,
    )


def tile_for(sheet: Sheet, settings: dict, canvas: tuple[int, int]) -> Tile:
    cell = require_int(settings["cell"], "cell", 0)
    columns = len(sheet.columns) - 1
    rows = len(sheet.rows) - 1
    if cell >= columns * rows:
        raise ValueError(f"Cell {cell} is outside the {columns} by {rows} sheet.")
    row, column = divmod(cell, columns)
    cell_x, cell_y = sheet.columns[column], sheet.rows[row]
    cell_width = sheet.columns[column + 1] - cell_x
    cell_height = sheet.rows[row + 1] - cell_y
    crop = settings.get("crop", sheet.crop or (0, 0, cell_width, cell_height))
    x, y, w, h = pixels(crop, 4, "cell crop")
    if min(x, y) < 0 or min(w, h) < 1 or x + w > cell_width or y + h > cell_height:
        raise ValueError(f"Crop {crop} does not fit cell {cell} ({cell_width}x{cell_height}).")
    dx, dy = pixels(settings.get("offset", [0, 0]), 2, "frame offset")
    scaled_width = round(w * sheet.scale)
    scaled_height = round(h * sheet.scale)
    if min(scaled_width, scaled_height) < 1:
        raise ValueError(f"Scale makes cell {cell} too small.")
    # Use the complete cell as the anchor. Tightening a crop cannot move the drawing.
    width, height = canvas
    left = round((width - cell_width * sheet.scale) / 2 + x * sheet.scale) + sheet.offset[0] + dx
    top = round((height - cell_height * sheet.scale) / 2 + y * sheet.scale) + sheet.offset[1] + dy
    return Tile(sheet.path, (cell_x + x, cell_y + y, w, h), scaled_width, scaled_height, left, top)


def load_timeline(path: Path) -> Timeline:
    spec = json.loads(path.read_text(encoding="utf-8-sig"))
    width = require_int(spec.get("width", 1920), "width", 2)
    height = require_int(spec.get("height", 1080), "height", 2)
    fps = require_int(spec.get("fps", 30), "fps", 1)
    if width % 2 or height % 2:
        raise ValueError("Output width and height must be even for H.264.")
    background = spec.get("background", "#ffffff")
    if not isinstance(background, str) or not re.fullmatch(r"(?:#[0-9A-Fa-f]{6}|[a-zA-Z]+)", background):
        raise ValueError("Use a six-digit hex color or a named FFmpeg background color.")
    default_scale = float(spec.get("scale", 1.0))
    sheets = {
        key: open_sheet(path.parent, settings, default_scale)
        for key, settings in spec["sheets"].items()
    }
    holds = tuple(
        Hold(
            tile_for(sheets[entry["sheet"]], entry, (width, height)),
            require_int(entry["hold"], "hold", 1),
        )
        for entry in spec["frames"]
    )
    if not holds:
        raise ValueError("The timeline must contain at least one frame hold.")
    audio_path = spec.get("audio")
    audio = locate(path.parent, audio_path) if audio_path is not None else None
    timeline = Timeline(width, height, fps, background, audio, holds)
    expected = spec.get("expect_frames")
    if expected is not None and timeline.frames != require_int(expected, "expect_frames", 1):
        raise ValueError(f"Timeline holds add up to {timeline.frames} frames, expected {expected}.")
    return timeline


def filter_for(cell: Tile, timeline: Timeline) -> str:
    x, y, width, height = cell.crop
    scaled_w, scaled_h = cell.scale_width, cell.scale_height
    pieces = ["format=rgb24", f"crop={width}:{height}:{x}:{y}:exact=1"]
    if (width, height) != (scaled_w, scaled_h):
        pieces.append(f"scale={scaled_w}:{scaled_h}:flags=lanczos")
    canvas_w, canvas_h = timeline.width, timeline.height
    left, top = cell.place_x, cell.place_y
    src_x, src_y = max(-left, 0), max(-top, 0)
    out_x, out_y = max(left, 0), max(top, 0)
    visible_w = min(scaled_w - src_x, canvas_w - out_x)
    visible_h = min(scaled_h - src_y, canvas_h - out_y)
    if min(visible_w, visible_h) < 1:
        raise ValueError("A sprite is completely outside the output canvas.")
    if src_x or src_y or visible_w != scaled_w or visible_h != scaled_h:
        pieces.append(f"crop={visible_w}:{visible_h}:{src_x}:{src_y}:exact=1")
    if visible_w != canvas_w or visible_h != canvas_h:
        pieces.append(f"pad={canvas_w}:{canvas_h}:{out_x}:{out_y}:color={timeline.background}")
    return ",".join(pieces)


def encode_still(cell: Tile, timeline: Timeline) -> bytes:
    command = [
        "ffmpeg", "-v", "error", "-nostdin", "-filter_threads", "1", "-i", str(cell.path),
        "-map", "0:v:0", "-vf", filter_for(cell, timeline), "-frames:v", "1",
        "-c:v", "png", "-compression_level", "2", "-threads", "1", "-f", "image2pipe", "pipe:1",
    ]
    result = subprocess.run(command, capture_output=True)
    if result.returncode or not result.stdout:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"Cannot extract {cell.crop} from {cell.path.name}: {detail}")
    return result.stdout


def assemble(timeline: Timeline, output: Path, workers: int) -> None:
    unique_cells = list(dict.fromkeys(hold.cell for hold in timeline.holds))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        sprites = dict(zip(unique_cells, pool.map(lambda cell: encode_still(cell, timeline), unique_cells)))

    output.parent.mkdir(parents=True, exist_ok=True)
    # Render beside the destination so that the verified result replaces it atomically.
    with tempfile.TemporaryDirectory(prefix="dog-assemble-", dir=output.parent) as scratch:
        scratch_path = Path(scratch)
        temporary = scratch_path / "combined.mp4"
        log = scratch_path / "ffmpeg.log"
        seconds = f"{timeline.frames / timeline.fps:.9f}"
        command = [
            "ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "png",
            "-framerate", str(timeline.fps), "-i", "pipe:0",
        ]
        if timeline.audio is not None:
            command.extend(["-i", str(timeline.audio)])
        command.extend([
            "-map", "0:v:0", "-t", seconds,
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        ])
        if timeline.audio is not None:
            command.extend([
                "-map", "1:a:0", "-af", "apad",
                "-c:a", "aac", "-ac", "2", "-ar", "48000", "-b:a", "192k",
            ])
        command.extend(["-movflags", "+faststart", str(temporary)])
        with log.open("wb") as problems, subprocess.Popen(command, stdin=subprocess.PIPE, stderr=problems) as process:
            try:
                for hold in timeline.holds:
                    for _ in range(hold.count):
                        process.stdin.write(sprites[hold.cell])
            except BrokenPipeError:
                pass
            finally:
                try:
                    process.stdin.close()
                except BrokenPipeError:
                    pass
            status = process.wait()
        if status:
            raise RuntimeError(log.read_text(encoding="utf-8", errors="replace").strip() or f"FFmpeg exited with {status}.")
        report = json.loads(run([
            "ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,nb_frames,width,height",
            "-of", "json", str(temporary),
        ]))["streams"]
        video = next((stream for stream in report if stream["codec_type"] == "video"), {})
        audio = next((stream for stream in report if stream["codec_type"] == "audio"), {})
        if int(video.get("nb_frames", 0)) != timeline.frames:
            raise RuntimeError(f"Encoded frame count is {video.get('nb_frames')}, expected {timeline.frames}.")
        expected_audio = "aac" if timeline.audio is not None else None
        if (video.get("codec_name"), video.get("width"), video.get("height"), audio.get("codec_name")) != (
            "h264", timeline.width, timeline.height, expected_audio,
        ):
            raise RuntimeError(f"Unexpected streams after encoding: {report}")
        temporary.replace(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path, help="UTF-8 JSON. Asset paths are relative to this file.")
    parser.add_argument("-o", "--output", type=Path, help="Output MP4 path.")
    parser.add_argument("--workers", type=int, default=4, help="Parallel still extractions.")
    parser.add_argument("--dry-run", action="store_true", help="Validate geometry and print the timeline.")
    args = parser.parse_args()
    if not args.dry_run and args.output is None:
        parser.error("--output is required unless --dry-run is set")
    try:
        timeline = load_timeline(args.timeline.resolve())
        for hold in timeline.holds:
            filter_for(hold.cell, timeline)
        if args.dry_run:
            report = {
                "frames": timeline.frames, "seconds": timeline.frames / timeline.fps,
                "width": timeline.width, "height": timeline.height, "fps": timeline.fps,
                "holds": [
                    {
                        "path": str(hold.cell.path), "crop": hold.cell.crop,
                        "scale": [hold.cell.scale_width, hold.cell.scale_height],
                        "offset_from_top_left": [hold.cell.place_x, hold.cell.place_y],
                        "hold": hold.count,
                    }
                    for hold in timeline.holds
                ],
            }
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return
        output = args.output.resolve()
        assemble(timeline, output, max(1, args.workers))
        print(f"{timeline.frames} frames / {timeline.frames / timeline.fps:.3f} seconds — {output}")
    except (KeyError, TypeError, ValueError, OSError, RuntimeError) as failure:
        parser.exit(2, f"{failure}\n")


if __name__ == "__main__":
    main()
