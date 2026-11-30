"""Render a manuscript diagram using the locally installed Mermaid CLI."""

import hashlib
import shutil
import subprocess  # nosec B404
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from med_paper_assistant.shared.path_guard import normalize_relative_filename, resolve_child_path


def render_mermaid_png(figures_dir: Path, filename: str, source: str) -> tuple[Path, Path]:
    """Keep a revision of the source and its reviewed image together on retries or edits."""
    name = normalize_relative_filename(
        filename, default_suffix=".mmd", allowed_suffixes={".mmd"}, field_name="Mermaid filename"
    )
    if not source.strip():
        raise ValueError("Mermaid source is empty.")
    cli = shutil.which("mmdc") or shutil.which("mmdc", path=str(Path(sys.executable).parent))
    if cli is None:
        raise ValueError("Install @mermaid-js/mermaid-cli and its browser on the MCP host (mmdc).")

    figures_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=figures_dir) as scratch:
        staged_source = Path(scratch) / "diagram.mmd"
        staged_image = Path(scratch) / "diagram.png"
        staged_source.write_text(source, encoding="utf-8")
        result = subprocess.run(  # nosec B603 - fixed CLI arguments; source is a data file
            [cli, "-i", str(staged_source), "-o", str(staged_image), "-b", "white", "-s", "2"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=90,
            check=False,
        )
        if result.returncode:
            raise ValueError(f"Mermaid CLI failed: {result.stderr.strip()[:1500]}")
        with Image.open(staged_image, formats=["PNG"]) as image:
            image.verify()
        digest = hashlib.sha256(source.encode("utf-8") + b"\x00")
        with staged_image.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
        stem = f"{Path(name).stem}-{digest.hexdigest()[:16]}"
        source_path = resolve_child_path(figures_dir, f"{stem}.mmd")
        image_path = resolve_child_path(figures_dir, f"{stem}.png")
        staged_source.replace(source_path)
        staged_image.replace(image_path)
    return source_path, image_path
