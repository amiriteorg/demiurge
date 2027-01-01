# The scan app

Bonk Scan, version 0.3. Records a room with an iPhone Pro or iPad Pro. The recording goes to a Mac, and [`scan.py`](../scan.py) makes the copy of the room there.

It is the app from the [archived Bonk repository](../../archive/README.md) (MIT, [LICENSE](LICENSE)) with a better recording. The 3D view on the phone works as before.

## What you see while scanning

| In the camera picture | Means |
|---|---|
| Dark, with stripes | Not recorded yet |
| Amber | Recorded, but too fast, from more than 2.5 m away, or too briefly. Once more, slowly |
| Nothing special | Done |

So you wipe the room clean. An arrow points to the nearest place that you missed, when none is on the screen, and "Finish" says how many are left. Where the sensor can't see, on
black cloth, glass and mirrors, the app stops asking after a few calm tries.

"Done" follows what the Mac does with the recording: enough sure readings, near and held calmly, and two photos in which a smeared dot covers at most 6 mm of the
surface. [`CoverageMap.swift`](BonkScan/CoverageMap.swift) remembers that for every 5 cm of surface, [`Coverage.metal`](BonkScan/Coverage.metal) draws it, and `./replay.sh my-room.scan out/` plays a
recording on a Mac and writes what the screen would have shown.

The 3D view hides behind the camera picture now. The button "3D" shows it.

**Do the colours tell the truth?** We played three public recordings that come with a laser scan of the room, and looked at how far the recorded surface is from the laser's.
They are fast recordings, so only 3 to 10 % of the surface came out as "done". The app's logic ran on a Mac here; the recordings and the laser are real.

| | Within 2 cm of the laser | More than 5 cm off, or missing |
|---|---:|---:|
| "Done" | 91 to 94 % | 0 to 0.5 % |
| Amber | 82 to 93 % | 0.3 to 0.5 % |
| Striped, but seen a little | 60 to 71 % | 12 to 16 % |

*Corrected on 1 January 2027, a few hours after we first published it: [the laser had been put together wrongly](../RESULT-2.md#we-had-put-the-laser-together-wrongly).*

**Bare wall (0.3.1).** With nothing but white wall in the picture, the phone can lose its place without noticing. In a real scan of nine minutes that happened three times, by up to
13 cm, and built pieces of a second wall. Now the app says "Only bare wall: keep an edge or a thing in view". On that recording it would have warned all three times, and in 6 % of all
photos. The limit was chosen on the same recording, so how well it does in other rooms isn't known yet.

## What changed in 0.2

| | 0.1 | 0.2 | Why |
|---|---|---|---|
| Photos | One a second | **Three a second, each from the calmest moment** of its third of a second | With one a second, the copy lost a quarter of the fine detail. [Measured](../RESULT.md) |
| Depth | Up to five a second, each mixed from several moments | Up to ten a second, each from one moment | The Mac weighs every picture by itself |
| Colours | Could drift during a scan | The camera's tint is held once it has settled | The same wall has the same colour everywhere |
| Hints | | "Slower: a full turn takes 20 seconds", "Go closer", "End where you began", "Back at the start" | Fast scans had worse sizes in our test rooms, and closed loops take the drift out |
| Old recordings | The ninth recording deleted the first | Nothing gets deleted. The app warns when space is short | A home has more than eight rooms |
| To the Mac | Two files, by hand from the Files app | One button, "Send to Mac", and one file | |

It also asks for a brighter picture only in dark rooms: in a lit one, that turned white walls into blank paper.

**Tested on a Mac** ([`test.sh`](test.sh)): the logic that picks moments and that decides what is done, and the file format. **On an iPhone:** one real scan with 0.2, 3.5 minutes, 618
photos, complete, and one with 0.3.0, nine minutes, 1,624 photos, three a second to the end. **Not yet on an iPhone:** the word about bare wall of 0.3.1.

## Build

You need a Mac with Xcode, [XcodeGen](https://github.com/yonaskolb/XcodeGen), Rust and an Apple developer account.

```sh
./test.sh                      # the logic and the file format, without a phone
TEAM=YOURTEAM ./build.sh "My iPhone"     # build and install; recordings on the phone stay
```

## The file

`<name>.scan` is a chain of records, written as they come. If the app is stopped in the middle, the file is called `<name>.scan.part`, and `scan.py` still reads everything up to
there. The format is described at the top of [`HomeRecorder.swift`](BonkScan/HomeRecorder.swift). A minute takes about 200 MB. The app also still writes the old `.bonkcap` and `.photos`.
