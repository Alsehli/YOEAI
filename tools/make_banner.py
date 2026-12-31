"""Render both GitHub banners on Windows with Edge and the existing mascot."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    edge = os.environ.get("EDGE_PATH") or shutil.which("msedge") or (
        Path(os.environ.get("ProgramFiles(x86)", "C:/Program Files (x86)"))
        / "Microsoft/Edge/Application/msedge.exe"
    )
    out = ROOT / "docs/images"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        page = tmp / "banner.html"
        shutil.copyfile(ROOT / "tools/yoeai-banner.html", page)
        shutil.copyfile(ROOT / "editions/lite/source/assets/yoeai-mascot.png", tmp / "mascot.png")
        for name, height, fragment in (("yoeai-header", 400, ""), ("social-preview", 640, "#social")):
            target = tmp / (name + ".png")
            subprocess.run([
                str(edge), "--headless=new", "--disable-gpu", "--no-first-run",
                "--disable-extensions", "--force-device-scale-factor=1",
                f"--user-data-dir={tmp / 'profile'}", f"--window-size=1280,{height}",
                f"--screenshot={target}", page.as_uri() + fragment,
            ], check=True, timeout=60, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            header = target.read_bytes()[:24]
            if header[16:24] != (1280).to_bytes(4, "big") + height.to_bytes(4, "big"):
                raise ValueError(f"Unexpected banner dimensions for {name}")
            shutil.copyfile(target, out / target.name)


if __name__ == "__main__":
    main()
