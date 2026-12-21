"""Canonical Node-API symbols exported by the runtime bridge."""

import os
from pathlib import Path
import subprocess as sp
import sys

ROOT = Path(__file__).resolve().parents[2]
SYMBOLS = ROOT / "crates/thinpack-engine-rquickjs/napi-symbols.txt"


def napi_symbols():
    return [line.strip() for line in SYMBOLS.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def check_napi_exports(xtask, path):
    expected = set(napi_symbols())
    # xtask can itself be the link-driver wrapper (Darwin); do not let the
    # capture environment turn a symbol inspection into a nested link capture.
    env = {key: value for key, value in os.environ.items() if key != "THINPACK_KIT_CAPTURE"}
    output = sp.check_output(
        [str(xtask), "napi-exports", str(path)], text=True, env=env,
    )
    actual = set(output.split())
    missing = expected - actual
    if missing:
        raise ValueError(f"{path} is missing Node-API exports: {sorted(missing)}")
    print(f"PASS Node-API exports present in {Path(path).name} ({len(expected)} symbols)", file=sys.stderr)
