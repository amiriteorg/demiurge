# The scan app

Bonk Scan, version 0.2. Records a room with an iPhone Pro or iPad Pro. The recording goes to a Mac, and [`scan.py`](../scan.py) makes the copy of the room there.

It is the app from the [archived Bonk repository](../../archive/README.md) (MIT, [LICENSE](LICENSE)) with a better recording. The 3D view on the phone works as before.

## What changed in 0.2

| | 0.1 | 0.2 | Why |
|---|---|---|---|
| Photos | One a second | **Three a second, each from the calmest moment** of its third of a second | With one a second, the copy lost a quarter of the fine detail. [Measured](../RESULT.md) |
| Depth | Up to five a second, each mixed from several moments | Up to ten a second, each from one moment | The Mac weighs every picture by itself |
| Colours | Could drift during a scan | The camera's tint is held once it has settled | The same wall has the same colour everywhere |
| Hints | | "Slower: a full turn takes 20 seconds", "Go closer", "End where you began", "Back at the start" | Fast scans had worse sizes in our test rooms, and closed loops take the drift out |
| Old recordings | The ninth recording deleted the first | Nothing gets deleted. The app warns when space is short | A home has more than eight rooms |
| To the Mac | Two files, by hand from the Files app | One button, "Send to Mac", and one file | |

**Tested:** the logic that picks moments, and the file format, on a Mac ([`test.sh`](test.sh)). The app builds, and it installs on an iPhone. **Not tested yet:** a real scan with it.

## Build

You need a Mac with Xcode, [XcodeGen](https://github.com/yonaskolb/XcodeGen), Rust and an Apple developer account.

```sh
./test.sh                      # the logic and the file format, without a phone
TEAM=YOURTEAM ./build.sh "My iPhone"     # build and install; recordings on the phone stay
```

## The file

`<name>.scan` is a chain of records, written as they come. If the app is stopped in the middle, the file is called `<name>.scan.part`, and `scan.py` still reads everything up to
there. The format is described at the top of [`HomeRecorder.swift`](BonkScan/HomeRecorder.swift). A minute takes about 200 MB. The app also still writes the old `.bonkcap` and `.photos`.
