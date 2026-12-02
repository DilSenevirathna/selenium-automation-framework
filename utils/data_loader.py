import json

from core.config import ROOT


def load_json(name: str):
    with open(ROOT / "testdata" / name, encoding="utf-8") as fh:
        return json.load(fh)
