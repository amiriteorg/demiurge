#!/usr/bin/env bash
# Tests the app's own logic on a Mac, then reads its file with load.py.
set -euo pipefail
cd "$(dirname "$0")"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
xcrun swiftc -O -o "$T/test" BonkScan/ScanPace.swift BonkScan/CoverageMap.swift BonkScan/HomeRecorder.swift Tests/main.swift
cp BonkScan/Assets.xcassets/AppIcon.appiconset/icon.png "$T/icon.png"
sips -s format jpeg -z 48 64 "$T/icon.png" --out "$T/photo.jpg" >/dev/null
"$T/test" "$T" "$T/photo.jpg"
cd .. && ${PYTHON:-uv run --no-project --python 3.12 --with-requirements requirements.txt python} - "$T" <<'P'
import sys
import numpy as np
from load import load
F = load(sys.argv[1] + "/made-up.scan")
assert len(F) == 3 and [f.time for f in F] == [0, 0.1, 0.2]
d, c = F[2].depth()
assert np.allclose(d, np.arange(12).reshape(3, 4) * 0.1 + 2.5) and (c == 2).all()
assert np.allclose(F[1].pose[:3, 3], [1, -4, 2])  # ARKit's (1, 2, 4), with z up
assert np.allclose(F[1].pose[:3, 2], [0, 1, 0])
assert [f.extra["sharp_photo"] for f in F] == [False, True, False]
assert F[1].photo().shape == (48, 64, 3) and F[1].extra["blur_px"] == 1.25
assert 1 <= len(load(sys.argv[1] + "/cut.scan")) < 3
print("  ok   load.py reads the file, and also one that was cut off")
P
