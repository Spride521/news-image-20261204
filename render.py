"""Render index.html to entry.png with headless Chromium (build time only).

Deterministic: local fonts, no network, fixed viewport 1024x1024.
Run: ~/workspace/.venv-playwright/bin/python render.py
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1024, "height": 1024},
                                device_scale_factor=1)
        page.goto(HERE.joinpath("index.html").as_uri())
        page.evaluate("document.fonts.ready")
        page.screenshot(path=str(HERE / "entry.png"))
        browser.close()
    print("wrote", HERE / "entry.png",
          os.path.getsize(HERE / "entry.png"), "bytes")


if __name__ == "__main__":
    main()
