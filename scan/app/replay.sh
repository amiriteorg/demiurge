#!/usr/bin/env bash
# Plays a recording on a Mac and writes what the scan screen would have shown. See Tests/replay.swift.
#
#   ./replay.sh RECORDING.scan OUT_FOLDER [EVERY]
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build/replay
cp Tests/replay.swift build/replay/main.swift
sed -i '' "s|#filePath|\"$PWD/Tests/replay.swift\"|" build/replay/main.swift
xcrun swiftc -O -o build/replay/replay BonkScan/ScanPace.swift BonkScan/CoverageMap.swift BonkScan/CoveragePainter.swift build/replay/main.swift
build/replay/replay "$@"
