import re
from datetime import datetime
from pathlib import Path

from core.config import ROOT

SHOT_DIR = ROOT / "reports" / "screenshots"


def save_screenshot(driver, test_name: str) -> Path:
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", test_name)[:120]
    path = SHOT_DIR / f"{safe}_{datetime.now():%H%M%S}.png"
    driver.save_screenshot(str(path))
    return path
