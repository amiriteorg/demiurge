# Archive

What came before Demiurge, closed on 2026-12-31 by the owner's decision. Each folder is a link to one exact commit of a
read-only repository, so a normal clone doesn't download any of it. Every branch and pull request is still there.

| Folder | What it was | Linked commit |
|---|---|---|
| `bonk` | Scan a room with a phone, simulate what is in it, drive a robot arm there. Pull requests #2 and #3 (driving) were never merged | `main` |
| `bonkbuild` | From "what a machine must do" to real parts, wiring and drawings | `main` |
| `genos` | A two-legged robot in simulation: CAD, physics, trained motions | The last of the stacked pull requests #7 to #14, which contains all the others |
| `genos-qdd` | A larger two-legged robot, another attempt | `main` |

`genos` is private, so its link opens only for people with access.

To look into one: `git submodule update --init archive/bonk`.

Take lessons and measurements from here, not code.
